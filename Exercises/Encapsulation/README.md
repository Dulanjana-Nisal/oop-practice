# Encapsulation in Python

Encapsulation means keeping an object's data private and controlling how that data is accessed or changed. It protects the object's internal state and ensures that invalid changes are prevented.

The example in [bank_account.py](bank_account.py) demonstrates encapsulation using a `BankAccount` class.

## Run the Example

From the repository root:

```powershell
python .\Encapsulation\bank_account.py
```

Example output:

```text
Account Holder: Dulanjana Nisal
Account Number: ****9012
Balance: Rs. 5000.00
Deposited: Rs. 1500.00
Withdrew: Rs. 800.00
Account Holder: Dulanjana Nisal
Account Number: ****9012
Balance: Rs. 5700.00
```

## Class: `BankAccount`

### Constructor

```python
BankAccount(account_holder, account_number, initial_balance=0)
```

- Stores the account holder name.
- Stores the account number as a private attribute.
- Starts with an encapsulated balance.
- Raises `ValueError` if the initial balance is negative.

## Encapsulated Attributes

### `__account_holder`

The account holder is stored in a private attribute.

Access is controlled through the `account_holder` property:

- The getter returns the stored name.
- The setter prevents empty or non-string names.
- The setter removes unnecessary whitespace from the name.

### `__account_number`

The complete account number is private.

The `account_number` property only returns the last four digits with the rest hidden:

```text
123456789012 -> ****9012
```

### `__balance`

The balance is private and can only be changed through `deposit()` or `withdraw()`.

The `balance` property allows reading the current balance but does not provide a public setter.

## Methods

### `deposit(amount)`

Adds money to the account.

- Accepts only a positive amount.
- Raises `ValueError` if the amount is zero or negative.
- Updates the private `__balance`.

### `withdraw(amount)`

Removes money from the account.

- Accepts only a positive amount.
- Raises `ValueError` if the amount is zero or negative.
- Raises `ValueError` if the withdrawal amount is greater than the balance.
- Updates the private `__balance` after validation.

### `get_account_details()`

Returns the account holder name, masked account number, and current balance.

## Properties

Python properties provide controlled access to private attributes.

```python
@property
def balance(self):
    return self.__balance
```

This property acts like a read-only attribute:

```python
print(account.balance)
```

The setter for `account_holder` demonstrates validation:

```python
account.account_holder = "Nisal"
```

Invalid values raise `ValueError`.

## Private Attributes

Attributes beginning with two underscores use Python name mangling:

```python
__balance
__account_number
```

These attributes are not intended to be accessed directly from outside the class. Public methods and properties provide controlled access.

## Encapsulation Benefits

- Prevents external code from corrupting the balance.
- Hides sensitive account details.
- Keeps validation in one place.
- Makes it easier to change internal implementation without changing how the object is used.
- Allows read-only or validated access to attributes.
