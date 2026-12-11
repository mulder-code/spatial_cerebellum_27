# latexmk settings, used locally and by the GitHub build.
# Run "latexmk" to build main.pdf, or "latexmk supplementary.tex" etc.
@default_files = ('main.tex');
$pdf_mode = 1;            # pdflatex -> PDF
$bibtex_use = 2;          # run biber when needed, clean its files with -c
$clean_ext = 'bbl run.xml synctex.gz';
