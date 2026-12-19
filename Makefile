# PenguenSQL Compile

.PHONY: compile

CC = gcc
BINDIR ?= /usr/bin
FAKEROOT ?= sudo

compile:
	turkishc main.turkc -o penguensql

clean:
	rm -rf penguensql

tools:
	@if [ ! -f TurkishC/turkishc.turkc ]; then \
		git clone https://github.com/mehmetdemir-tr/TurkishC; \
	fi
	cd TurkishC && cp turkishc.h /tmp/ && $(CC) -x c turkishc.turkc -o turkishc
	@mkdir -p "$(BINDIR)" 2>/dev/null || $(FAKEROOT) mkdir -p "$(BINDIR)"
	$(FAKEROOT) install -m 0755 TurkishC/turkishc "$(BINDIR)/turkishc"