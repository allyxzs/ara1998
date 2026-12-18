.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1998 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1998 demo
grafico:
	./bin/ara1998 grafico assets/grafico.svg
serve:
	./bin/ara1998 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1998 grafico /tmp/ara1998-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1998-grafico-check.svg
	./bin/ara1998 demo > /dev/null
	./bin/ara1998 glossary exemplo/glossary.json > /dev/null
clean:
	rm -rf target node_modules dist __pycache__ tools/__pycache__ bin/.ara*-bin
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
