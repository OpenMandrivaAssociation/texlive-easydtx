%global tl_name easydtx
%global tl_revision 72952
%global tl_bin_links edtx2dtx:%{_texmfdistdir}/scripts/easydtx/edtx2dtx.pl

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2.0
Release:	%{tl_revision}.1
Summary:	A simplified DTX format
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/support/easydtx
License:	gpl3+
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/easydtx.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/easydtx.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(easydtx.bin)
Provides:	texlive(%{tl_name}) = %{tl_revision}
Provides:	texlive(%{tl_name}.bin) = %{tl_revision}
Provides:	texlive-%{tl_name}.bin = %{EVRD}

%description
EasyDTX is a variant of the DTX format which eliminates the need for all
those pesky "macrocode" environments. Any line introduced by a single
comment counts as documentation, and documentation lines may be
indented. An .edtx file is converted to a .dtx by a little Perl script
called edtx2dtx. There is also a rudimentary Emacs mode, implemented in
easydoctex-mode.el, which takes care of fontification, indentation, and
forward and inverse search.

