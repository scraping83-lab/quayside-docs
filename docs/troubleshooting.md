# Troubleshooting

Common problems and how to fix them.

## The port is already in use

- Change `port` in [Configuration](configuration.md)
- Stop the other process with `lsof -i :4173`

## The preview never starts

- Run `quayside doctor` to check the install
- Confirm the branch exists on the remote
