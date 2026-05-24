.PHONY: all pdf clean

all: pdf

pdf:
	cd zh && TEXINPUTS=.:..: xelatex -halt-on-error -interaction=nonstopmode hott-online-zh.tex
	cd zh && BIBINPUTS=..: BSTINPUTS=..: bibtex hott-online-zh
	cd zh && makeindex hott-online-zh.idx
	cd zh && TEXINPUTS=.:..: xelatex -halt-on-error -interaction=nonstopmode hott-online-zh.tex
	cd zh && TEXINPUTS=.:..: xelatex -halt-on-error -interaction=nonstopmode hott-online-zh.tex

clean:
	find zh -maxdepth 1 -type f \( \
		-name '*.aux' -o -name '*.bbl' -o -name '*.blg' -o -name '*.brf' -o \
		-name '*.fdb_latexmk' -o -name '*.fls' -o -name '*.idx' -o -name '*.ilg' -o \
		-name '*.ind' -o -name '*.log' -o -name '*.out' -o -name '*.toc' -o \
		-name '*.xdv' -o -name '*.synctex.gz' \
	\) -delete
