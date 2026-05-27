import { api } from "./client";
import type { FinancingApplication } from "../types/application";

export const applicationApi = {
  list: async () => (await api.get<FinancingApplication[]>("/applications")).data,
  get: async (id: number) => (await api.get<FinancingApplication>(`/applications/${id}`)).data,
  verify: async (id: number) => (await api.post(`/applications/${id}/verify`)).data,
  report: async (id: number) => (await api.get(`/applications/${id}/report`)).data
};
