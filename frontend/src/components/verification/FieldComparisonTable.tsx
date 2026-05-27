export default function FieldComparisonTable() {
  const rows = [
    ["买方/卖方", "合同、发票、订单", "一致", "通过"],
    ["金额", "合同金额 vs 发票金额", "差异小于 5%", "通过"],
    ["日期链路", "订单-合同-发票-物流-验收", "顺序合理", "通过"],
    ["付款主体", "核心企业/买方", "需关注确权文件", "人工复核"]
  ];
  return (
    <div className="card overflow-hidden">
      <table className="w-full text-left text-sm">
        <thead className="bg-slate-50 text-slate-500"><tr>{["比对项", "来源", "结果", "状态"].map((h) => <th className="px-4 py-3" key={h}>{h}</th>)}</tr></thead>
        <tbody className="divide-y divide-slate-100">{rows.map((r) => <tr key={r[0]}>{r.map((c) => <td className="px-4 py-3" key={c}>{c}</td>)}</tr>)}</tbody>
      </table>
    </div>
  );
}
