from mcp.server import MCPServer
from orders import get_order

mcp = MCPServer("xiaomei-mall")


@mcp.tool()
def calc_shipping(price: float, province: str, is_cod: bool) -> str:
    """根据订单的实付金额，收货省份和是走货到付款，精确计算出运费"""
    if province in {"新疆", "内蒙古", "西藏"}:
        fee = 12
    elif price >= 99:
        fee = 0
    else:
        fee = 8
    if is_cod:
        fee += 10

    return f"计算结果：总运费{fee}元"


@mcp.tool()
def query_my_order(order_id: str) -> str:
    """根据订单号确认出订单的登录状态，以及订单的详细信息"""
    return get_order(order_id, "张三")


if __name__ == "__main__":
    mcp.run()
