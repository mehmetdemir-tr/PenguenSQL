# PenguenSQL Compile

.PHONY: compile

compile:
	turkishc main.turkc -o penguensql

clean:
	rm -rf penguensql

