Name:           libarchive
Version:        3.8.1
Release:        1
AutoReqProv:    no
Summary:        Library for handling streaming archive formats
License:        BSD-2-Clause
URL:            https://www.libarchive.org/
Source0:        https://github.com/libarchive/libarchive/releases/download/v3.8.1/libarchive-3.8.1.tar.gz
BuildRequires:  cc pkgconf
Requires:       zlib bzip2 xz zstd

%description
Libarchive is a programming library that can create and read several
different streaming archive formats.

%prep
%autosetup -n libarchive-3.8.1

%build
%configure --disable-static --without-lz4 --without-lzo2 --without-nettle \
  --without-xml2 --without-expat --disable-bsdtar --disable-bsdcat --disable-bsdcpio \
  --disable-bsdunzip
%make_build

%install
%make_install

%files
/usr/lib/libarchive.so*
/usr/lib/libarchive.la
/usr/lib/pkgconfig/libarchive.pc
/usr/include/archive.h
/usr/include/archive_entry.h
/usr/share/man
