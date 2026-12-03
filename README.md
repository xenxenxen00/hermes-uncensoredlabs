# hermes-uncensoredlabs

Model-provider plugin for [Hermes Agent](https://github.com/NousResearch/hermes-agent) that registers [UncensoredLabs](https://uncensoredlabs.dev) (`https://uncensoredlabs.dev/v1`).

## Setup

1. Create an API key in the [UncensoredLabs dashboard](https://uncensoredlabs.dev/dashboard/keys) (new accounts include a $0.10 no-card trial credit).
2. Export your API key:

```bash
export UNCENSOREDLABS_API_KEY="your-api-key"
```

3. Install the plugin in Hermes Agent and select `--provider uncensoredlabs` (or pick a model via `/model`).

## Models

Live model IDs, capabilities, context limits (1,048,576 tokens across the catalog), and pricing are loaded dynamically from `GET https://uncensoredlabs.dev/v1/models`:

- `deepseek-v4.1-flash-fast`
- `deepseek-v4.1-flash-1017-abliterated`
- `deepseek-v4.1-flash-abliterated-fast`
- `minimax-m3.1-flash`
- `kimi-k3.1-pro`
- `kimi-k3.1-pro-abliterated`
- `glm-5.3-abliterated`
- `glm-5.3-flash-abliterated`

## Scope & Privacy

This plugin registers a single `ProviderProfile` (`uncensoredlabs`) and adds no tools, hooks, middleware, shell commands, background processes, or self-updating code. Per [uncensoredlabs.dev/privacy](https://uncensoredlabs.dev/privacy), prompts and responses are not stored or logged, and paid accounts support Stealth Mode for zero request-metadata retention.

## License

MIT
