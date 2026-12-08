# Bug reports

Defects found by the automated suite with the `problem_user` account.

---

## BUG-01: every product shows the same image

| Field | Value |
|---|---|
| Test | `tests/ui/test_inventory.py::test_each_product_has_its_own_image` |
| Severity | Major (customers cannot see what they buy) |
| Priority | High |
| Environment | Chrome (headless), https://www.saucedemo.com |
| Status | To confirm on first run |

**Steps to reproduce**
1. Open https://www.saucedemo.com
2. Log in as `problem_user` / `secret_sauce`
3. Look at the product images

**Expected:** each of the 6 products shows its own picture.
**Actual:** the products share the same picture.

---

## BUG-02: sorting by name Z to A has no effect

| Field | Value |
|---|---|
| Test | `tests/ui/test_inventory.py::test_sorting_works_for_problem_user` |
| Severity | Minor |
| Priority | Medium |
| Status | To confirm on first run |

**Steps to reproduce**
1. Log in as `problem_user`
2. Choose "Name (Z to A)" in the sort menu

**Expected:** products listed from Z to A.
**Actual:** the order does not change.

---

## BUG-03: checkout cannot be completed

| Field | Value |
|---|---|
| Test | `tests/ui/test_checkout.py::test_problem_user_can_complete_checkout` |
| Severity | Critical (blocks the purchase) |
| Priority | High |
| Status | To confirm on first run |

**Steps to reproduce**
1. Log in as `problem_user`, add two products, open the cart, click Checkout
2. Type a first name, a last name and a postal code, click Continue

**Expected:** the order summary opens.
**Actual:** the last name field does not keep its value and the form shows "Last Name is required".
