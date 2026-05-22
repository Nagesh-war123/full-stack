import { useEffect, useState } from "react";
import { createProduct, deleteProduct, getProducts, updateProduct } from "./api";

const emptyForm = {
  name: "",
  description: "",
  price: "",
  quantity: "",
  in_stock: true,
};

export default function App() {
  const [products, setProducts] = useState([]);
  const [form, setForm] = useState(emptyForm);
  const [editingId, setEditingId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  async function loadProducts() {
    try {
      setLoading(true);
      setError("");
      const data = await getProducts();
      setProducts(data);
    } catch (err) {
      setError("Could not load products. Make sure FastAPI is running on http://127.0.0.1:8000");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadProducts();
  }, []);

  function handleChange(event) {
    const { name, value, type, checked } = event.target;
    setForm((currentForm) => ({
      ...currentForm,
      [name]: type === "checkbox" ? checked : value,
    }));
  }

  function validateForm() {
    if (form.name.trim().length < 2) return "Product name must have at least 2 characters.";
    if (Number(form.price) <= 0) return "Price must be greater than 0.";
    if (Number(form.quantity) < 0) return "Quantity must be 0 or more.";
    return "";
  }

  async function handleSubmit(event) {
    event.preventDefault();

    const validationError = validateForm();
    if (validationError) {
      setError(validationError);
      return;
    }

    const productPayload = {
      name: form.name,
      description: form.description || null,
      price: Number(form.price),
      quantity: Number(form.quantity),
      in_stock: form.in_stock,
    };

    try {
      setLoading(true);
      setError("");
      setMessage("");

      if (editingId) {
        await updateProduct(editingId, productPayload);
        setMessage("Product updated successfully.");
      } else {
        await createProduct(productPayload);
        setMessage("Product created successfully.");
      }

      setForm(emptyForm);
      setEditingId(null);
      await loadProducts();
    } catch (err) {
      const apiMessage = err.response?.data?.detail;
      setError(typeof apiMessage === "string" ? apiMessage : "Something went wrong while saving the product.");
    } finally {
      setLoading(false);
    }
  }

  function handleEdit(product) {
    setEditingId(product.id);
    setForm({
      name: product.name,
      description: product.description || "",
      price: String(product.price),
      quantity: String(product.quantity),
      in_stock: product.in_stock,
    });
    setMessage("");
    setError("");
  }

  async function handleDelete(productId) {
    const confirmed = window.confirm("Are you sure you want to delete this product?");
    if (!confirmed) return;

    try {
      setLoading(true);
      setError("");
      setMessage("");
      await deleteProduct(productId);
      setMessage("Product deleted successfully.");
      await loadProducts();
    } catch (err) {
      setError("Could not delete product.");
    } finally {
      setLoading(false);
    }
  }

  function handleCancelEdit() {
    setEditingId(null);
    setForm(emptyForm);
    setError("");
    setMessage("");
  }

  return (
    <main className="page">
      <section className="hero">
        <div>
          <p className="eyebrow">FastAPI + React</p>
          <h1>Product Management Frontend</h1>
          <p>
            This frontend connects to your FastAPI backend and lets you create,
            read, update, and delete products.
          </p>
        </div>
        <button className="secondary-button" onClick={loadProducts} disabled={loading}>
          Refresh Products
        </button>
      </section>

      <section className="layout">
        <form className="card form-card" onSubmit={handleSubmit}>
          <h2>{editingId ? "Edit Product" : "Add Product"}</h2>

          <label>
            Product Name
            <input name="name" value={form.name} onChange={handleChange} placeholder="Example: Laptop" />
          </label>

          <label>
            Description
            <textarea name="description" value={form.description} onChange={handleChange} placeholder="Example: Gaming laptop" rows="4" />
          </label>

          <div className="two-columns">
            <label>
              Price
              <input name="price" value={form.price} onChange={handleChange} placeholder="75000" type="number" min="0" step="0.01" />
            </label>

            <label>
              Quantity
              <input name="quantity" value={form.quantity} onChange={handleChange} placeholder="2" type="number" min="0" />
            </label>
          </div>

          <label className="checkbox-row">
            <input name="in_stock" checked={form.in_stock} onChange={handleChange} type="checkbox" />
            In stock
          </label>

          {error && <div className="alert error">{error}</div>}
          {message && <div className="alert success">{message}</div>}

          <div className="button-row">
            <button className="primary-button" type="submit" disabled={loading}>
              {editingId ? "Update Product" : "Create Product"}
            </button>

            {editingId && (
              <button className="secondary-button" type="button" onClick={handleCancelEdit} disabled={loading}>
                Cancel
              </button>
            )}
          </div>
        </form>

        <section className="card list-card">
          <div className="list-header">
            <h2>Products</h2>
            <span>{products.length} item(s)</span>
          </div>

          {loading && <p className="muted">Loading...</p>}
          {!loading && products.length === 0 && <p className="muted">No products yet. Add your first product.</p>}

          <div className="product-list">
            {products.map((product) => (
              <article className="product-card" key={product.id}>
                <div>
                  <div className="product-title-row">
                    <h3>{product.name}</h3>
                    <span className={product.in_stock ? "badge success-badge" : "badge danger-badge"}>
                      {product.in_stock ? "In stock" : "Out of stock"}
                    </span>
                  </div>

                  <p>{product.description || "No description provided."}</p>

                  <div className="product-meta">
                    <span>₹ {product.price}</span>
                    <span>Qty: {product.quantity}</span>
                    <span>ID: {product.id}</span>
                  </div>
                </div>

                <div className="product-actions">
                  <button onClick={() => handleEdit(product)}>Edit</button>
                  <button className="danger-button" onClick={() => handleDelete(product.id)}>Delete</button>
                </div>
              </article>
            ))}
          </div>
        </section>
      </section>
    </main>
  );
}
