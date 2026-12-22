Name:           expat
Version:        2.11.0
Release:        1
AutoReqProv:    no
Summary:        An XML parser library
License:        MIT
URL:            https://libexpat.github.io/
Source0:        https://github.com/libexpat/libexpat/releases/download/R_2_11_0/expat-2.11.0.tar.xz
BuildRequires:  cc

%description
Expat is a stream-oriented XML parser library written in C.

%prep
%autosetup -n expat-2.11.0

%build
%configure --disable-static --without-docbook
%make_build

%install
%make_install
rm -f %{buildroot}/usr/lib/libexpat.la

%files
/usr/bin/xmlwf
/usr/include/expat.h
/usr/include/expat_config.h
/usr/include/expat_external.h
/usr/lib/libexpat.so*
/usr/lib/pkgconfig/expat.pc
/usr/lib/cmake/expat-2.11.0
/usr/share/doc/expat
/usr/share/man/man1/xmlwf.1
