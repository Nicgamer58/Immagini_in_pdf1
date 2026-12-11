import pytest
from PIL import Image
from pypdf import PdfReader

from immagini_in_pdf import immagini_in_pdf


def crea(cartella, nome, modo="RGB"):
    Image.new(modo, (100, 80), "red").save(cartella / nome)


def test_un_pdf_con_tutte_le_pagine(tmp_path):
    crea(tmp_path, "a.png", "RGBA")  # con trasparenza
    crea(tmp_path, "b.jpg")
    crea(tmp_path, "c.bmp")
    out = tmp_path / "out.pdf"
    assert immagini_in_pdf(tmp_path, out) == 3
    assert len(PdfReader(out).pages) == 3


def test_ordine_naturale(tmp_path):
    for n in ("img10.png", "img2.png", "img1.png"):
        crea(tmp_path, n)
    out = tmp_path / "out.pdf"
    assert immagini_in_pdf(tmp_path, out) == 3


def test_cartella_vuota(tmp_path):
    with pytest.raises(ValueError):
        immagini_in_pdf(tmp_path, tmp_path / "out.pdf")
