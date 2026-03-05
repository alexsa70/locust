.PHONY: run test report clean install

install:
	pip install -r requirements.txt

run:
	locust -f locustfile.py --config=locust.ini

test:
	locust -f locustfile.py --config=locust.ini --headless --run-time=30s

report:
	locust -f locustfile.py --config=locust.ini --headless --run-time=30s --html=report.html --csv=results

clean:
	rm -rf __pycache__ src/__pycache__ src/*/__pycache__
	rm -rf .pytest_cache
	rm -rf html-report
	rm -f *.html *.csv results_*
