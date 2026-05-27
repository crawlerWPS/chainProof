import { api } from "./client";
import type { Enterprise } from "../types/enterprise";

export const enterpriseApi = {
  list: async () => (await api.get<Enterprise[]>("/enterprises")).data,
  get: async (id: number) => (await api.get<Enterprise>(`/enterprises/${id}`)).data
};
