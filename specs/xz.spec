Name:           xz
Version:        5.8.1
Release:        1
AutoReqProv:    no
Summary:        LZMA compression utilities
License:        0BSD AND LGPL-2.1-or-later AND GPL-2.0-or-later
URL:            https://tukaani.org/xz/
Source0:        https://github.com/tukaani-project/xz/releases/download/v5.8.1/xz-5.8.1.tar.gz
BuildRequires:  cc

%description
XZ Utils are a set of programs for compressing and decompressing files
in the .xz format (liblzma).

%prep
%autosetup -n xz-5.8.1

%build
%configure --disable-static --disable-doc --disable-nls
%make_build

%install
%make_install

%files
/usr/bin/xz
/usr/bin/unxz
/usr/bin/xzcat
/usr/bin/xzdec
/usr/bin/lzma
/usr/bin/unlzma
/usr/bin/lzcat
/usr/bin/lzmadec
/usr/bin/lzmainfo
/usr/bin/lzcmp
/usr/bin/lzdiff
/usr/bin/lzegrep
/usr/bin/lzfgrep
/usr/bin/lzgrep
/usr/bin/lzless
/usr/bin/lzmore
/usr/bin/xzcmp
/usr/bin/xzdiff
/usr/bin/xzegrep
/usr/bin/xzfgrep
/usr/bin/xzgrep
/usr/bin/xzless
/usr/bin/xzmore
/usr/lib/liblzma.so*
/usr/lib/liblzma.la
/usr/lib/pkgconfig/liblzma.pc
/usr/include/lzma.h
/usr/include/lzma
/usr/share/man
