# BUG_REPORT - Toolshop BUGGY

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot),
and you can say what was expected and what happened. Several red tests from one defect = one bug.

Run: `BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest tests/buoi4/test_b4_loose.py -v --screenshot only-on-failure --tracing retain-on-failure`, 2026-12-01

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Authentication | Empty login form submits without displaying required field errors | Medium | `test_b4_d_login_empty_form_stays_on_login` |
| BUG-002 | Header & Search UI | Header menu "Contact" and Search button misspelled as "Contakt" and "Serch" | Low | `test_b4_e_header_has_contact_and_search` |
| BUG-003 | Shopping Cart | Cart line total displays `$0.00` instead of `unit_price * quantity` | High | `test_b4_b_cart_has_a_total` |
| BUG-004 | Product Detail | Adding product to cart displays error toast `"Oeps, something went wrong."` | High | `test_b4_a_add_to_cart_shows_a_toast` |
| BUG-005 | Search API | `GET /products/search?q=wrench` returns unrelated products | High | `test_b4_g_search_api_finds_wrench` |

## BUG-001 - Empty login form submits without displaying required field errors

- **Feature:** Authentication (Login)
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/auth/login`.
  2. Leave both the Email and Password fields empty.
  3. Click the **Login** button (`data-test="login-submit"`).
- **Expected:** Validation error messages `"Email is required"` and `"Password is required"` appear below the respective input fields (as observed on PROD).
- **Actual:** No validation error messages (`data-test="email-error"` or `data-test="password-error"`) are displayed on the page.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_d_login_empty_form_stays_on_login`
- **Evidence:** `docs/screenshots/BUG-001.png`, trace in `test-results/tests-buoi4-test-b4-loose-py-test-b4-d-login-empty-form-stays-on-login-chromium/trace.zip`
- **Notes:** None.

## BUG-002 - Header menu "Contact" and Search button misspelled as "Contakt" and "Serch"

- **Feature:** Navigation Header & Search Control
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open the home page `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Observe the **Contact** link in the top navigation bar.
  3. Observe the **Search** submit button next to the search input box on the left sidebar.
- **Expected:** Navigation link displays `"Contact"` and search button displays `"Search"`.
- **Actual:** Navigation link displays `"Contakt"` and search button displays `"Serch"`.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_e_header_has_contact_and_search`
- **Evidence:** `docs/screenshots/BUG-002.png`, trace in `test-results/tests-buoi4-test-b4-loose-py-test-b4-e-header-has-contact-and-search-chromium/trace.zip`
- **Notes:** Typo on `"Contakt"` also appears across all pages sharing the header navigation bar.

## BUG-003 - Cart line total displays `$0.00` instead of `unit_price * quantity`

- **Feature:** Shopping Cart Calculation
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/` and select **Combination Pliers** (`$14.15`).
  2. Set quantity to `2` and click **Add to cart**.
  3. Open the shopping cart (`/#/checkout`) and inspect the line price for **Combination Pliers**.
- **Expected:** The line price equals `$28.30` (`$14.15 * 2`).
- **Actual:** The line price displays `$0.00` (`0.0`).
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total`
- **Evidence:** `docs/screenshots/BUG-003.png`, trace in `test-results/tests-buoi4-test-b4-loose-py-test-b4-b-cart-has-a-total-chromium/trace.zip`
- **Notes:** None.

## BUG-004 - Adding product to cart displays error toast `"Oeps, something went wrong."`

- **Feature:** Product Detail (Add to Cart)
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/` and click on **Combination Pliers**.
  2. Click **Add to cart**.
  3. Observe the toast notification message.
- **Expected:** Toast notification displays `"Product added to shopping cart."`.
- **Actual:** Danger toast notification displays `"Oeps, something went wrong."`.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_a_add_to_cart_shows_a_toast`
- **Evidence:** `docs/screenshots/BUG-004.png`, trace in `test-results/tests-buoi4-test-b4-loose-py-test-b4-a-add-to-cart-shows-a-toast-chromium/trace.zip`
- **Notes:** None.

## BUG-005 - `GET /products/search?q=wrench` returns unrelated products

- **Feature:** Product Search API
- **Environment:** https://api-with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Send `GET https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench`.
  2. Inspect the `name` field of every item in the returned `data` array.
- **Expected:** Every returned product name matches the search keyword `"wrench"`.
- **Actual:** API returns `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']` — 3 out of 4 items do not contain `"wrench"`.
- **Detected by:** `tests/buoi4/test_b4_loose.py::test_b4_g_search_api_finds_wrench`
- **Evidence:** Pytest API failure output (`AssertionError`) in `report-buggy.html`
- **Notes:** None.
