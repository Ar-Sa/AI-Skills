---
title: Fetch Data in Server Components
impact: CRITICAL
impactDescription: Can avoid client-side fetch-after-hydration patterns; bundle and latency effects depend on implementation
tags: rsc, data-fetching, server, async
---

## Fetch Data in Server Components

Fetch data directly in Server Components when the data belongs on the server. This can avoid client fetch-after-hydration and keep server-only code out of the client bundle, but it does not automatically eliminate waterfalls: start independent requests concurrently and stream lower-priority content where supported.

**Incorrect (client-side data fetching):**

```typescript
'use client'

import { useState, useEffect } from 'react'

export function UserProfile({ userId }: { userId: string }) {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch(`/api/users/${userId}`)
      .then(res => res.json())
      .then(data => {
        setUser(data)
        setLoading(false)
      })
  }, [userId])

  if (loading) return <Skeleton />
  return <Profile user={user} />
}
// Waterfall: HTML → JS → Hydrate → Fetch → Render
```

**Correct (Server Component data fetching):**

```typescript
// Server Component - no 'use client' directive
export async function UserProfile({ userId }: { userId: string }) {
  const user = await fetch(`https://api.example.com/users/${userId}`)
    .then(res => res.json())

  return <Profile user={user} />
}
// Single request, data in HTML, no client JS for fetching
```

**With loading state:**

```typescript
import { Suspense } from 'react'

export function UserProfileWrapper({ userId }: { userId: string }) {
  return (
    <Suspense fallback={<Skeleton />}>
      <UserProfile userId={userId} />
    </Suspense>
  )
}

async function UserProfile({ userId }: { userId: string }) {
  const user = await getUser(userId)
  return <Profile user={user} />
}
```
