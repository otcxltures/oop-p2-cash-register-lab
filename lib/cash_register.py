#!/usr/bin/env python3

class CashRegister:
  """A simple cash register model.

  Attributes:
    discount (int): percentage discount 0-100 applied to total when requested.
    total (float): running total of the register.
    items (list): list of item names (repeated per quantity).
    previous_transactions (list): list of dicts recording past transactions.
  """

  def __init__(self, discount=0):
    # Validate and set discount (must be integer between 0 and 100 inclusive).
    try:
      discount_int = int(discount)
    except Exception:
      print("Not valid discount")
      discount_int = 0

    if discount_int < 0 or discount_int > 100:
      print("Not valid discount")
      discount_int = 0

    self.discount = discount_int
    self.total = 0.0
    self.items = []
    self.previous_transactions = []

  def add_item(self, item, price, quantity=1):
    """Add an item to the register.

    Updates `total`, appends `item` to `items` `quantity` times and
    records a transaction dict in `previous_transactions`.
    """
    # Update total
    self.total += price * quantity

    # Update items list (repeat item name per quantity)
    for _ in range(quantity):
      self.items.append(item)

    # Record the transaction so it can be voided later
    self.previous_transactions.append({
      'item': item,
      'price': price,
      'quantity': quantity,
    })

  def apply_discount(self):
    """Apply the registered discount to the total.

    If a discount is present (>0) the total is reduced and a success
    message is printed. If no discount, print an informational message.
    """
    if not self.discount:
      print("There is no discount to apply.")
      return

    self.total = self.total * (100 - self.discount) / 100.0

    # Format output without trailing .0 when the total is an integer value
    if float(self.total).is_integer():
      print(f"After the discount, the total comes to ${int(self.total)}.")
    else:
      print(f"After the discount, the total comes to ${self.total}.")

  def void_last_transaction(self):
    """Remove the last transaction from the register, adjusting total and items."""
    if not self.previous_transactions:
      return

    last = self.previous_transactions.pop()
    amount = last['price'] * last['quantity']
    # Subtract the amount from the total
    self.total -= amount

    # Remove the items (last occurrence(s)) from the items list.
    # We remove by value quantity times.
    for _ in range(last['quantity']):
      try:
        # remove will remove the first matching item; to ensure
        # we remove items that were added, we remove from the end
        # by reversing the list pop logic: find last index and pop.
        idx = len(self.items) - 1 - self.items[::-1].index(last['item'])
        self.items.pop(idx)
      except ValueError:
        # item not found; ignore
        pass

