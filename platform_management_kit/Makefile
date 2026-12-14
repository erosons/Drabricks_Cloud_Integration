# Platform kit tasks. Run from platform_management_kit/.
PY ?= python3
CONFIG ?= 01_discovery/discovery_config.yaml

.PHONY: help install check test validate names discover drift as-built demo docs serve

help:            ## list targets
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-10s %s\n", $$1, $$2}'

install:         ## install tooling dependencies
	$(PY) -m pip install -r requirements.txt

check: validate test names  ## everything CI runs (offline)

validate:        ## validate registers against registers/schema/registers.yaml
	$(PY) tools/validate_registers.py

test:            ## offline unit tests (tools + bundle template)
	$(PY) -m pytest tools/tests 04_implementation/bundle_template/tests -q

names:           ## report naming deviations in the inventory
	$(PY) tools/validate_names.py

discover:        ## run discovery from $(CONFIG) (needs platform access)
	$(PY) tools/discover.py all --config $(CONFIG)

drift:           ## reconcile Terraform state: make drift STATES="state_prd.json state_uc.json"
	$(PY) tools/tf_drift.py $(STATES)

as-built:        ## regenerate 06_as_built/generated from registers
	$(PY) tools/generate_as_built.py

demo:            ## rebuild the fictional example in 06_as_built/example_generated
	$(PY) tools/demo.py

docs: as-built   ## build the documentation site into site/
	$(PY) tools/stage_docs.py && mkdocs build --strict

serve: as-built  ## preview the documentation site locally (re-run after edits)
	$(PY) tools/stage_docs.py && mkdocs serve
