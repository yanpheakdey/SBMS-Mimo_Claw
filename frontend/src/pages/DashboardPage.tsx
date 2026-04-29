import { Card, Row, Col, Statistic, Typography, Spin } from "antd";
import {
  DollarOutlined,
  ShoppingCartOutlined,
  TeamOutlined,
  WarningOutlined,
} from "@ant-design/icons";
import { useQuery } from "@tanstack/react-query";
import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import api from "../api/client";

const { Title } = Typography;

interface DashboardData {
  monthly_sales: { total: number; count: number };
  monthly_revenue: number;
  pending_orders: { count: number; total: number };
  monthly_expenses: number;
  customers: { total: number; new_this_month: number };
  inventory: { total_products: number; low_stock_count: number };
  sales_trend: { month: string; total: number }[];
}

export default function DashboardPage() {
  const { data, isLoading } = useQuery<DashboardData>({
    queryKey: ["dashboard"],
    queryFn: () => api.get("/dashboard/").then((r) => r.data),
  });

  if (isLoading) return <Spin size="large" style={{ display: "block", marginTop: 100 }} />;
  if (!data) return null;

  const netProfit = data.monthly_revenue - data.monthly_expenses;

  return (
    <div>
      <Title level={3}>Dashboard</Title>

      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="Monthly Revenue"
              value={data.monthly_revenue}
              precision={2}
              prefix="$"
              valueStyle={{ color: "#3f8600" }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="Monthly Expenses"
              value={data.monthly_expenses}
              precision={2}
              prefix="$"
              valueStyle={{ color: "#cf1322" }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="Net Profit"
              value={netProfit}
              precision={2}
              prefix="$"
              valueStyle={{ color: netProfit >= 0 ? "#3f8600" : "#cf1322" }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="Pending Orders"
              value={data.pending_orders.count}
              prefix={<ShoppingCartOutlined />}
              suffix={`($${data.pending_orders.total.toFixed(2)})`}
            />
          </Card>
        </Col>
      </Row>

      <Row gutter={[16, 16]} style={{ marginTop: 16 }}>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="Total Customers"
              value={data.customers.total}
              prefix={<TeamOutlined />}
              suffix={`(+${data.customers.new_this_month} this month)`}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="Active Products"
              value={data.inventory.total_products}
              prefix={<ShoppingCartOutlined />}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="Low Stock Alerts"
              value={data.inventory.low_stock_count}
              prefix={<WarningOutlined />}
              valueStyle={{ color: data.inventory.low_stock_count > 0 ? "#cf1322" : "#3f8600" }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="Monthly Sales"
              value={data.monthly_sales.count}
              prefix={<DollarOutlined />}
              suffix={`($${data.monthly_sales.total.toFixed(2)})`}
            />
          </Card>
        </Col>
      </Row>

      <Card title="Revenue Trend (Last 6 Months)" style={{ marginTop: 16 }}>
        <ResponsiveContainer width="100%" height={300}>
          <AreaChart data={data.sales_trend}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="month" />
            <YAxis />
            <Tooltip formatter={(value: number) => [`$${value.toFixed(2)}`, "Revenue"]} />
            <Area
              type="monotone"
              dataKey="total"
              stroke="#1890ff"
              fill="#1890ff"
              fillOpacity={0.1}
            />
          </AreaChart>
        </ResponsiveContainer>
      </Card>
    </div>
  );
}
