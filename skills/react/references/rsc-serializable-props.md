---
title: Pass Only Serializable Props to Client Components
impact: HIGH
impactDescription: prevents runtime errors, ensures correct hydration
tags: rsc, serializable, props, boundary
---

## Pass Only Serializable Props to Client Components

Props passed from Server to Client Components must use React-supported serializable values. This is a framework protocol, not JSON serialization: built-ins such as `Date`, `Map`, `Set`, `ArrayBuffer`/typed arrays, `bigint`, promises, JSX, and Server Functions are supported. Arbitrary class instances and ordinary functions are not.

**Incorrect (non-serializable props):**

```typescript
// Server Component
export function ProductPage({ product }) {
  function handleAddToCart() {  // Function - not serializable
    console.log('Added!')
  }

  return (
    <ProductCard
      product={product}
      onAdd={handleAddToCart}      // ❌ Function
      formatter={new Intl.NumberFormat()}  // ❌ Arbitrary class instance
      callback={() => {}}          // ❌ Ordinary function
    />
  )
}
// Error: Functions cannot be passed to Client Components
```

**Correct (serializable props only):**

```typescript
// Server Component
export function ProductPage({ product }) {
  return (
    <ProductCard
      productId={product.id}      // ✅ String
      productName={product.name}  // ✅ String
      price={product.price}       // ✅ Number
      tags={product.tags}         // ✅ Array of primitives
      metadata={{                 // ✅ Plain object
        sku: product.sku,
        inStock: product.inStock
      }}
      createdAt={product.createdAt}     // ✅ Date is a supported value
    />
  )
}

// components/ProductCard.tsx
'use client'

export function ProductCard({ productId, productName, price }) {
  function handleAddToCart() {
    // Define action in Client Component
    addToCart(productId)
  }

  return (
    <button onClick={handleAddToCart}>
      Add {productName} - ${price}
    </button>
  )
}
```

**Supported values include:** primitives, globally registered symbols, strings, arrays, maps, sets, typed arrays, `ArrayBuffer`, `Date`, plain objects with serializable properties, Server Functions, JSX elements, and promises. Check the [React reference](https://react.dev/reference/rsc/use-client) for the exact current constraints; arbitrary classes, null-prototype objects, ordinary functions, and non-global symbols are not supported.


Source: [React “use client” reference: serializable props](https://react.dev/reference/rsc/use-client).
