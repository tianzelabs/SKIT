# Run and serve the replay

Clone the [SKIT repository](https://github.com/tianzelabs/SKIT) and enter `product/`, or [download main as a ZIP](https://github.com/tianzelabs/SKIT/archive/refs/heads/main.zip), unpack it, and enter `SKIT-main/product/`. The `product/` directory can be copied and run on its own. From that directory, run the commands below.

To package a standalone download from a checkout, run `git archive --format=zip --output=skit-product.zip HEAD:product` from the repository root. Python uses its standard-library SQLite module. The report includes all the data and code needed by the browser.

```sh
out=$(mktemp -d)
mkdir "$out/site"
python3 experiments/sql-perceptron/run.py "$out/perceptron.sqlite"
python3 experiments/sql-perceptron/report.py "$out/perceptron.sqlite" "$out/site/index.html"
```

Open `$out/site/index.html` directly for offline use. To serve it on the local machine, run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$out/site"
```

Visit [the local replay](http://127.0.0.1:8000/). For a static host, publish only the generated `index.html`. The SQLite file stays outside the web root and can be queried locally. The attention experiment runs separately as a [command-line verifier](experiments/sql-attention/README.md).
