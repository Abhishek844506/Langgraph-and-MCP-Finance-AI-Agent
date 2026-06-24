from mcp.server.fastmcp import FastMCP

mcp = FastMCP("FinanceTools")

@mcp.tool()
def calculate_sip(
    monthly_investment: float,
    annual_return: float,
    years: int
):

    monthly_rate = annual_return / 12 / 100
    months = years * 12

    future_value = (
        monthly_investment *
        (((1 + monthly_rate) ** months - 1) / monthly_rate) *
        (1 + monthly_rate)
    )

    return {
        "future_value": round(future_value, 2)
    }

if __name__ == "__main__":
    mcp.run()