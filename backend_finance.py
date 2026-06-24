from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from pydantic import BaseModel
from typing import TypedDict, Literal
from dotenv import load_dotenv
import asyncio
import json

load_dotenv()


# Using openai model
model = ChatOpenAI(model="gpt-4o-mini")


# State
class FinanceState():
    query: str
    intent: str
    response: str



# MCP Client
mcp_client = MultiServerMCPClient(
    {
        "sip": {
            "command": "python",
            "args": ["sip_server.py"],
            "transport": "stdio"
        },

        "yfinance": {
                "command": "pipx",
                "args": ["run", "yfinance-mcp-server"],
                "transport": "stdio"
        }
    }
)

# structred schema for intent classification
class IntentSchema(BaseModel):
    intent: Literal["stock", "news", "sip" , "other"]

# Model invoking for structured output
structured_model = model.with_structured_output(IntentSchema)

# SIP calculation structured schema
class SIPSchema(BaseModel):
    monthly_investment: float
    annual_return: float
    years: int

# model invoking for structured output
sip_model = model.with_structured_output(SIPSchema)

# Structured schema for company symbol excraction
class StockSchema(BaseModel):
    symbol: str

#invoking structured model
stock_model = model.with_structured_output(StockSchema)

# Nodes function
async def find_intent(state: FinanceState):

    query = state["query"]

    response = structured_model.invoke(
        f"""
        Classify the query into one of:
        stock
        news
        sip

        Query: {query}
        """
    )

    return {
        "intent": response.intent
    }


async def stock_analysis(state: FinanceState):

    query = state["query"]

    data = stock_model.invoke(f"""
        Extract the Yahoo Finance ticker symbol for the company mentioned.
        Rules:
        - Return the exact Yahoo Finance ticker symbol.
        - For Indian stocks use .NS suffix.

        Examples:

        Apple -> AAPL
        Tesla -> TSLA
        Microsoft -> MSFT

        TCS -> TCS.NS
        Infosys -> INFY.NS
        Tech Mahindra -> TECHM.NS
        HDFC Bank -> HDFCBANK.NS

        If the company is private:
        return symbol = PRIVATE

        Query: {query}"""
    )

    symbol = data.symbol.strip().upper()

    tools = await mcp_client.get_tools()

    stock_tool = next(
        tool for tool in tools
        if tool.name == "get_stock_info"
    )

    result = await stock_tool.ainvoke(
        {
            "symbol": symbol
        }
    )
    if symbol == "PRIVATE":
        return {
            "response": "This company is not publicly traded, so stock information is unavailable."
        }
    else:
        summary_prompt = f"""
                    Summarize the following stock information in a user-friendly format in fixed 3 lines only which is given in example:
                    Example : 
                    Company Name : Apple Inc.
                    Current Price: $295.63 

                    The stock is currently trading at $295.63 with a gain of 1.38% today.
                    {result}"""

        summary = model.invoke(summary_prompt)

        return {
            "response": summary.content
        }


async def market_news(state: FinanceState):

    query = state["query"]

    prompt = f"""
        Extract only the stock ticker symbol.
        Query: {query}
        Return only the ticker symbol."""

    extraction = model.invoke(prompt)

    symbol = extraction.content.strip().upper()

    tools = await mcp_client.get_tools()

    news_tool = next(
        tool for tool in tools
        if tool.name == "get_stock_news"
    )

    news_result = await news_tool.ainvoke(
        {
            "symbol": symbol
        }
    )

    summary = model.invoke(
        f"""
    Summarize the following company news in a concise and user-friendly manner in 5 bullets points only : {news_result}
        """
    )

    return {
        "response": summary.content
    }


async def calculate_sip(state: FinanceState):

    query = state["query"]

    data = sip_model.invoke(query)


    try:
        monthly_investment = data.monthly_investment
        annual_return = data.annual_return
        years = data.years

    except Exception:
        return {
            "response": "Please provide SIP details like: SIP of 5000 for 10 years at 12%."
        }

    tools = await mcp_client.get_tools()

    sip_tool = next(
        tool for tool in tools
        if tool.name == "calculate_sip"
    )

    result = await sip_tool.ainvoke(
        {
            "monthly_investment": monthly_investment,
            "annual_return": annual_return,
            "years": years
        }
    )
    future_value = json.loads(result[0]["text"])["future_value"]

    return {
        "response": f"Calculated future Value is : ₹{future_value:,.2f}"
    }

def other_query(state: FinanceState):
    return {
        "response": """
                I can currently help with 
                Company Stock Price , 
                Company Stock News ,
                SIP Calculations.  

                Please ask a query related to these topics.
                """
                    }


# Router
def check_intent(state: FinanceState):
    return state["intent"]



# Graph
graph = StateGraph(FinanceState)


# Node
graph.add_node("find_intent", find_intent)
graph.add_node("stock_analysis", stock_analysis)
graph.add_node("market_news", market_news)
graph.add_node("calculate_sip", calculate_sip)
graph.add_node("other_query" , other_query)


# Edge
graph.add_edge(START, "find_intent")

graph.add_conditional_edges(
    "find_intent",
    check_intent,
    {
        "stock": "stock_analysis",
        "news": "market_news",
        "sip": "calculate_sip",
        "other" : "other_query"
    }
)

graph.add_edge("stock_analysis", END)
graph.add_edge("market_news", END)
graph.add_edge("calculate_sip", END)
graph.add_edge("other_query" , END)

workflow = graph.compile()