%global tl_name upmendex
%global tl_revision 77845

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.22
Release:	%{tl_revision}.1
Summary:	Multilingual index processor
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/indexing/upmendex
License:	bsd3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/upmendex.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/upmendex.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(upmendex.bin)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package is a multilingual index processor with the following
features: Mostly compatible with makeindex and upper compatible with
mendex. Supports UTF-8 and works with upLaTeX, XeLaTeX and LuaLaTeX.
Supports Latin (including non-English), Greek, Cyrillic, Korean Hangul
and Chinese Han (Hanzi ideographs) scripts, as well as Japanese Kana.
Supports four kinds of sort orders (Pinyin, Radical-Stroke, Stroke and
Zhuyin) for Chinese Han scripts (Hanzi ideographs). Support Brahmic
(Bengali, Devanagari, Gurmukhi, Gujarati, Kannada, Lao, Malayalam,
Oriya, Sinhala, Tamil, Telugu, Thai), Arabic and Hebrew scripts
(experimental). Applies International Components for Unicode (ICU) for
sorting process.

