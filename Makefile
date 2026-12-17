.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1250 demo
grafico:
	./bin/ara1250 grafico assets/grafico.svg
serve:
	./bin/ara1250 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1250 grafico /tmp/ara1250-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1250-grafico-check.svg
	./bin/ara1250 demo > /dev/null
	./bin/ara1250 prices exemplo/precos.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
