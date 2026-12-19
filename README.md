# uAgents8 templates

Starter agents for [uAgents8](https://uagents8.com), one folder each. Every folder is a complete,
standalone project with its own `uagents8.json`, tests and README.

| Folder | Template | Size |
| --- | --- | --- |
| [`langgraph/`](langgraph/) | LangGraph starter | T |
| [`crewai/`](crewai/) | CrewAI starter | S |
| [`openai-agents/`](openai-agents/) | OpenAI Agents SDK starter | T |
| [`cometapi/`](cometapi/) | CometAPI starter | T |

## Deploy one

- **One click**: in the dashboard, **+ Deploy Agent -> Source -> Start with a template**, then pick
  the template. Only that template's folder is built.
- **From Git, by hand**: deploy this repository and set **Root directory** to the template's folder,
  for example `langgraph`.

## Copy one template

GitHub has no "download one folder", and **Use this template** would copy every template. To start
your own agent from one of them:

```sh
git clone --depth 1 https://github.com/uagents8/templates.git templates
cp -R templates/langgraph my-agent
```

Push `my-agent` to a repository of yours and deploy it from Git. If you keep it inside a larger
repository, set **Root directory** to its folder.

## Updates

When we change a template here, agents already deployed from it keep running the version they were
built from; their owner presses **Redeploy** to build the latest version.

## Maintenance

CI checks every folder on every push and once a week (`.github/workflows/ci.yml`): lint, smoke
tests, and a call to the running server. A separate weekly job (`.github/workflows/deploy-check.yml`)
deploys each template to the platform with a test account and deletes it again.
