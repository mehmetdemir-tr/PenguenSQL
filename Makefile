# TurkishSQL Makefile

.PHONY: compile

compile:
	turkishc main.turkc -o turkishsql

clean:
	rm -rf turkishsql

