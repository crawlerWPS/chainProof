export type Enterprise = {
  id: number;
  name: string;
  credit_code: string;
  enterprise_type: string;
  industry: string;
  region: string;
  role_type: string;
  is_core: boolean;
  risk_level: "low" | "medium" | "high";
};
