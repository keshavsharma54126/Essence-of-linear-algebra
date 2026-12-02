# Math for ML: build and checks.  First time: make setup
PY ?= .venv/bin/python

.PHONY: setup build data check smoke all

setup:
	python3 -m venv .venv
	.venv/bin/pip install -q -r requirements.txt

build:
	$(PY) build.py

# regenerate the question data from the generators (they are deterministic)
data:
	$(PY) src/linear-algebra/tests_gen.py >/dev/null
	$(PY) tools/check_problems.py --write >/dev/null

check: build
	$(PY) tools/frozen.py check
	$(PY) tools/check_answers.py
	@mkdir -p .smoke; if $(PY) tools/check_problems.py > .smoke/check_problems.log; then tail -2 .smoke/check_problems.log; else cat .smoke/check_problems.log; exit 1; fi
	@mkdir -p .smoke; if $(PY) tools/check_test_code.py > .smoke/check_test_code.log; then tail -2 .smoke/check_test_code.log; else cat .smoke/check_test_code.log; exit 1; fi
	$(PY) tools/check_data.py
	$(PY) tools/check_js.py
	@echo "ALL CHECKS PASSED"

smoke: build
	sh tools/smoke.sh

all: check smoke
