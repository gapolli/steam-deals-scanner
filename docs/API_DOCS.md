# Steam Store API Documentation

Reference guide for the public Steam Store API endpoints utilized by the Steam Deals Scanner application.

---

## Endpoints

### 1. Featured Categories Storefront

Fetches current featured deals, regional highlights, and promotional banners from the Steam storefront.

*   **URL**: `https://store.steampowered.com/api/featured/`
*   **Method**: `GET`
*   **Headers**: 
    *   `User-Agent`: `SteamDealsScanner/1.2.0 (CLI Tool; Gaming Community Project)`
*   **Query Parameters**:
    *   `cc` (Optional/Recommended): ISO country code (e.g., `br` for Brazil) to enforce regional currency constraints (BRL) and local catalog pricing rules.

#### Raw JSON Response Schema Snapshot
The endpoint returns a nested structure divided into storefront capsule sections. The scanner maps items inside `large_capsules`, `exclusive_deals`, `small_capsules`, `featured_win`, `featured_mac`, and `featured_linux`.

```json
{
  "large_capsules": [
    {
      "id": 730,
      "type": 0,
      "name": "Counter-Strike 2",
      "discounted": true,
      "discount_percent": 85,
      "original_price": 9990,
      "final_price": 1498,
      "currency": "BRL",
      "large_capsule_image": "https://steamstatic.com...",
      "small_capsule_image": "https://steamstatic.com...",
      "headline": "Top Seller Promotion",
      "controller_support": "full"
    }
  ],
  "exclusive_deals": [],
  "small_capsules": [],
  "status": 1
}
```

#### Key Node Definitions Map
*   `id` (*int*): The unique numerical application identifier (`AppID`) assigned by Valve.
*   `name` (*string*): The canonical display title of the game.
*   `discounted` (*boolean*): Evaluation flag indicating if a markdown price state is currently active.
*   `discount_percent` (*int*): The raw integer scaling percentage value representing the price drop (0-100).
*   `original_price` (*int*): Base catalog price represented in currency subunits (e.g., 9990 cents means R$ 99.90).
*   `final_price` (*int*): Current execution checkout price represented in currency subunits (e.g., 1498 cents means R$ 14.98).

---

### 2. Application Price Overview Details

Alternative granular lookup endpoint utilized to pull detailed pricing specs for individual applications.

*   **URL**: `https://store.steampowered.com/api/appdetails`
*   **Method**: `GET`
*   **Query Parameters**:
    *   `appids` (Required): Target numerical AppID token.
    *   `fields` (Optional): Scope filter block used to restrict payload weight (`price_overview` reduces server overhead).

#### Raw JSON Response Schema Snapshot
```json
{
  "730": {
    "success": true,
    "data": {
      "price_overview": {
        "currency": "BRL",
        "initial": 9990,
        "final": 1498,
        "discount_percent": 85,
        "initial_formatted": "R\$ 99,90",
        "final_formatted": "R\$ 14,99"
      }
    }
  }
}
```

---

## Edge Cases and API Volatility Notes

### 1. The Integer Price Constraint
The Steam Store API returns financial assets as raw integers rather than fractional floating-point data to safeguard decimal precision during calculations. Programmatic engines must systematically divide these node integer outputs by `100.0` to display standard localized ledger formats.

### 2. Limited-Time Free Items Representation
When an application converts into a temporary 100% discount deal (free to own), the endpoint parameters typically mutate into:
*   `discount_percent`: `100` or `0` (varies by campaign setup)
*   `final_price`: `0`
Our system normalizes these configurations systematically to guarantee that limited promotional listings are captured under the business logic rules.
