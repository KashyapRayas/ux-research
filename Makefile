.PHONY: check install install-project install-opencode zip clean

check:
	bash scripts/check.sh

install:
	./install.sh

# Project installs go into another project: make install-project DIR=/path/to/project
install-project:
	@test -n "$(DIR)" || { echo "usage: make install-project DIR=/path/to/project"; exit 1; }
	cd "$(DIR)" && "$(CURDIR)/install.sh" --project

install-opencode:
	@test -n "$(DIR)" || { echo "usage: make install-opencode DIR=/path/to/project"; exit 1; }
	cd "$(DIR)" && "$(CURDIR)/install.sh" --opencode

zip:
	rm -f ux-design.zip
	zip -rq ux-design.zip ux-design
	@echo "Wrote ux-design.zip"

clean:
	rm -f ux-design.zip
