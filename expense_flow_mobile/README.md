# <img src="assets/icon_app.png" width="48" height="48"> expense_flow_mobile

# Setup
```./scripts/setup.sh``` 

Get dependencies, generate models and translations.
## Env

```
.env.prod
.end.demo
```

Create .env files and fill with proper keys:
```
API_BASE_URL=<api_base_url>
CHAT_WEBSOCKET_URL=<chat_base_url>
API_KEY=<api_key>
```

## Flavors
```flutter run --flavor prod -t lib/main_prod.dart```

There are 2 flavors ```prod``` and ```demo```.

# Tests

```melos run coverage:full```

Run tests with coverage.

```./scripts/generate_coverage_helpers.sh```

Generate fake tests with class imports to include in code coverage.
