# Conventional Commits — HolbieBot

## Commit history

```text
a3a05f0 docs: document HolbieBot usage and tests
3b4dc19 tests: implement unittest
c37c0c9 refactor: set energy's limit in a separated validator
dd48ddc3 refactor: set limits to energy value
a1f5d028 feat: implement deploy function
```

## Commit type explanations

- **feat:** Introduces the deployment simulation feature.
- **fix:** Corrects the energy validation behavior by restricting energy values to the range of 0 to 100.
- **refactor:** Extracts energy validation into a separate function without changing the existing behavior.
- **test:** Adds unit tests covering normal, negative, and excessive energy values.
- **docs:** Documents the bot's behavior, usage, and testing instructions.

## Lessons learned

While reviewing my commit history, I identified two naming mistakes. The commit introducing energy validation should have used `fix` instead of `refactor`, because it changes the application's behavior. Additionally, `test` should have been used instead of `tests`.

This exercise helped me understand that commit types should describe the purpose of a change rather than simply the files or functions being modified.
