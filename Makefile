.PHONY: check install install-project install-opencode zip clean

check:
	bash scripts/check.sh

install:
	./install.sh

install-project:
	./install.sh --project

install-opencode:
	./install.sh --opencode

zip:
	rm -f ux-design.zip
	zip -rq ux-design.zip ux-design
	@echo "Wrote ux-design.zip"

clean:
	rm -f ux-design.zip
