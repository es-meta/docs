PACKAGE=docs

PDF = $(PACKAGE).pdf

all: pdf

pdf:
	pdflatex -interaction=nonstopmode $(PACKAGE); \
	makeindex $(PACKAGE) && \
	biber $(PACKAGE) && \
	pdflatex $(PACKAGE) && \
	makeglossaries $(PACKAGE) && \
	pdflatex $(PACKAGE)

watch:
	latexmk -pdf -pvc $(PACKAGE)

docclean:
	$(RM)  *.log *.aux \
	*.cfg *.glo *.idx *.toc \
	*.ilg *.ind *.out *.lof \
	*.lot *.bbl *.blg *.gls *.cut *.hd \
	*.dvi *.ps *.thm *.tgz *.zip *.rpi \
	*.fdb_latexmk *.fls

clean: docclean

distclean: clean
	$(RM)  *.pdf

.PHONY: all docclean clean distclean
.SILENT: pdf
