Name:           zstd
Version:        1.5.7
Release:        1
AutoReqProv:    no
Summary:        Zstandard compression and decompression library and tools
License:        BSD-3-Clause AND GPL-2.0-only
URL:            https://facebook.github.io/zstd/
Source0:        https://github.com/facebook/zstd/releases/download/v1.5.7/zstd-1.5.7.tar.gz
BuildRequires:  cc

%description
Zstandard is a fast lossless compression algorithm and reference
implementation (libzstd) with CLI tools.

%prep
%autosetup -n zstd-1.5.7

%build
make zstd-release CC="%{__cc}" CFLAGS="%{optflags}"
make -C lib libzstd.a libzstd.so.1.5.7 CC="%{__cc}" CFLAGS="%{optflags} -fPIC"

%install
make install DESTDIR=%{buildroot} PREFIX=%{_prefix} \
  BINDIR=%{_bindir} LIBDIR=%{_libdir} INCLUDEDIR=%{_includedir} \
  MAN1DIR=%{_mandir}/man1 PKGCONFIGDIR=%{_libdir}/pkgconfig

%files
/usr/bin/zstd
/usr/bin/zstdcat
/usr/bin/unzstd
/usr/bin/zstdmt
/usr/bin/zstdless
/usr/bin/zstdgrep
/usr/lib/libzstd.so*
/usr/lib/libzstd.a
/usr/lib/pkgconfig/libzstd.pc
/usr/include/zstd.h
/usr/include/zdict.h
/usr/include/zstd_errors.h
/usr/share/man/man1/zstd.1
/usr/share/man/man1/zstdcat.1
/usr/share/man/man1/unzstd.1
/usr/share/man/man1/zstdless.1
/usr/share/man/man1/zstdgrep.1
