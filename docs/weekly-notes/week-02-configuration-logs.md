# Week 2: Make configuration and failure predictable

## Settings

**Variable Names**:

- `app_env`: Application environment. Values = `['local', 'test', 'cloud']`
- `log_level`: Logging level. Values= `['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']`
- `database_url`: Database URL. Currently optional.

`app_env` value is set from the environment variable `APP_ENV`. It is a mandatory field and case-sensitive.

`log_level` value is set from the environment variable `LOG_LEVEL`. It is optional and case-insensitive. By default, the value is set to `INFO`. The `LOG_LEVEL` may contain spaces which will be stripped and upper cased.

`database_url` is kept as empty now as there is no database connection needed. I will add it later and explain the validation rules at that time. So, even with a missing `DATABASE_URL` in the environment, the app will run. If the `DATABASE_URL` contains space then it will be stripped before passing it to `database_url`. Connection check does not happen here.

The `app_level`, `log_level` and `database_url` are all of type string. Any input of other type will raise invalid configuration error.


## Error Experiment

Following example demonstrates the error when `APP_ENV` is set to an invalid value.

```
$ APP_ENV=dev uv run python main-project/scripts/validate_event.py examples/event.json 
Configuration failure: Invalid APP_ENV value. Possible values: ['local', 'test', 'cloud']
```
Another example demonstrating invalid `LOG_LEVEL` value.

```
$ APP_ENV=cloud LOG_LEVEL=verbose uv run python main-project/scripts/validate_event.py examples/event.json 
Configuration failure: LOG_LEVEL can be: ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
```

Error exit codes are divided in the following manner currently:

- 0 -> success
- 1 -> Unexpected error
- 2 -> Input error/Application error
- 3 -> Configuration error

Invalid JSON will return 2 and log the error.

```
$ APP_ENV=cloud LOG_LEVEL=debug uv run python main-project/scripts/validate_event.py examples/invalid-event.json 
{"timestamp": "2026-12-06T09:49:21.070821+00:00", "level": "WARNING", "logger": "app.event", "request_id": null, "error_code": "VALIDATION_ERROR", "message": "external_id can't be empty", "exception_type": null}

$ echo $?
2
```

Malformed JSON text will also return 2 and log the error as follows.

```
$ APP_ENV=cloud LOG_LEVEL=debug uv run python main-project/scripts/validate_event.py examples/malformed-json.json 
{"timestamp": "2026-12-06T09:50:20.524236+00:00", "level": "WARNING", "logger": "app.event", "request_id": null, "error_code": "VALIDATION_ERROR", "message": "Event input is an invalid JSON", "exception_type": null}

$ echo $?
2
```

## Log Redaction

Logging will not expose sensitive data through developer awareness. While logging any information, developer must not expose the payload. Only the event id and type are exposed during event validation.

Exception logging won't show the traceback as it may expose data. Only a safe generic message will be shown. When exception is logged, the exception type is also logged along with the information on where that specific exception was raised for debugging purpose.

## Checks

`make check` will run the ruff, mypy and pytest at once. Ruff will make sure that the code structure is compliant with the best practice. mypy makes sure the static type checking is in place and pytest makes sure the test cases are all passing.

Result:

```
$ make check
ruff check .
All checks passed!
mypy main-project/app
Success: no issues found in 6 source files
pytest -q
..uuuuuuuuuuuuuuuuu.......................                                                                                            [100%]
25 passed, 17 subtests passed in 0.05s
```
