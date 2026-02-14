## Profiling Execution time

CProfile can be used to check Function calls and their time.

After that, we can check the most expensive function and where it is taking the most time using *line_profiler*.

Add the profile decorator in your code.

```python
from line_profiler import profile

@profile
def main():
    ...
```

You can use the `LINE_PROFILE` variable to get the results.

```bash
LINE_PROFILE=1 uv run main.py
```

After that, profile will provide you with the python command for checking the results:
```bash
uv run python -m line_profiler -rtmz profile_output.lprof
```


#### Memory Profiler

Memray is a very decent package to check where your memory is getting allocated at the peak consumption.

You can include memray by using the command:
```bash
uv run python -m memray run -o output.bin main.py
```

After that, you can create the HTML file for viewing:
```bash
uv run python -m memray flamegraph output.bin
```

You can now use the generated HTML file to check the biggest allocation happening at peak memory usage.
