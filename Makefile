# Interactive build manual: see manual/README.md ("Rebuild").
PYTHON := uv run --no-project python -I
SITE := $(PYTHON) manual/tools/build_site.py manual/src/steps.json manual/build docs/manual \
	--repo . --template manual/src/viewer.html

.PHONY: manual manual-check

# Model, then the page and its markdown twin (docs/manual/, docs/wiring/build-order.md).
manual:
	$(PYTHON) manual/src/components.py manual/build/components.json
	$(PYTHON) manual/tools/build_model.py manual/src/manifest.json manual/build
	$(SITE) --md

# Must end with "0 problems, 0 warnings".
manual-check:
	$(SITE) --check
