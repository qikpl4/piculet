Name:           bzip2
Version:        1.0.8
Release:        1
AutoReqProv:    no
Summary:        A file compression and decompression utility
License:        BSD-4-Clause-like
URL:            https://sourceware.org/bzip2/
Source0:        https://sourceware.org/pub/bzip2/bzip2-1.0.8.tar.gz
BuildRequires:  cc

%description
bzip2 is a freely available, patent-free, high-quality data compression
program and library (libbz2).

%prep
%autosetup -n bzip2-1.0.8

%build
make -f Makefile-libbz2_so CC="%{__cc}" CFLAGS="%{optflags} -fPIC"
make CC="%{__cc}" CFLAGS="%{optflags}"

%install
install -d %{buildroot}%{_bindir} %{buildroot}%{_libdir} %{buildroot}%{_includedir} \
           %{buildroot}%{_mandir}/man1
install -m 755 bzip2 bzip2recover %{buildroot}%{_bindir}/
ln -sf bzip2 %{buildroot}%{_bindir}/bunzip2
ln -sf bzip2 %{buildroot}%{_bindir}/bzcat
install -m 644 bzlib.h %{buildroot}%{_includedir}/
install -m 644 libbz2.a %{buildroot}%{_libdir}/
install -m 755 libbz2.so.1.0.8 %{buildroot}%{_libdir}/
ln -sf libbz2.so.1.0.8 %{buildroot}%{_libdir}/libbz2.so.1.0
ln -sf libbz2.so.1.0 %{buildroot}%{_libdir}/libbz2.so
install -m 644 bzip2.1 %{buildroot}%{_mandir}/man1/
install -m 755 bzgrep %{buildroot}%{_bindir}/
ln -sf bzgrep %{buildroot}%{_bindir}/bzegrep
ln -sf bzgrep %{buildroot}%{_bindir}/bzfgrep

%files
/usr/bin/bzip2
/usr/bin/bunzip2
/usr/bin/bzcat
/usr/bin/bzip2recover
/usr/bin/bzgrep
/usr/bin/bzegrep
/usr/bin/bzfgrep
/usr/lib/libbz2.so*
/usr/lib/libbz2.a
/usr/include/bzlib.h
/usr/share/man/man1/bzip2.1
