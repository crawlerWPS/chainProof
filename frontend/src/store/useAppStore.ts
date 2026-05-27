import { create } from "zustand";

type AppStore = {
  selectedApplicationId: number;
  setSelectedApplicationId: (id: number) => void;
};

export const useAppStore = create<AppStore>((set) => ({
  selectedApplicationId: 1,
  setSelectedApplicationId: (id) => set({ selectedApplicationId: id })
}));
