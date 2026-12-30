# Data rule

No real customer data goes into code, test files, tickets or AI tools: names, emails, phone numbers,
addresses, ID numbers, payment, bank or health details, contracts, database copies, logs, screenshots.

# If a secret leaks

1. **Rotate.** Change the password or key at once. Removing it from history does not do this.
2. **Check logs.** Look for use of the old value in cloud, application and GitHub logs.
3. **Clean.** Remove it from history with `git filter-repo --replace-text`, force push, then ask
   GitHub Support to remove saved copies. Everyone takes a fresh clone.
4. **Notify.** Legal, customers and authorities as required.
5. **Learn.** Add the check that would have stopped it.
