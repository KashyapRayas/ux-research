Audit our checkout flow. Users complain they have to re-enter everything when a card is declined.

Here's what it looks like: Three steps (address → payment → review). No progress indicator. On decline, the page reloads to step 1 with empty fields. The error is a toast that disappears after 4s. The "Place order" button shows no loading state. Back button exits to the cart and clears the promo code.
