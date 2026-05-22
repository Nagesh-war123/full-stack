import axios from "axios";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

export async function getProducts() {
  const response = await api.get("/products");
  return response.data;
}

export async function createProduct(product) {
  const response = await api.post("/products", product);
  return response.data;
}

export async function updateProduct(productId, product) {
  const response = await api.patch(`/products/${productId}`, product);
  return response.data;
}

export async function deleteProduct(productId) {
  await api.delete(`/products/${productId}`);
}
