Name:           popt
Version:        1.19
Release:        1
AutoReqProv:    no
Summary:        C library for parsing command line parameters
License:        MIT
URL:            https://rpm.org/
Source0:        https://ftp.osuosl.org/pub/blfs/conglomeration/popt/popt-1.19.tar.gz
BuildRequires:  cc

%description
Popt is a C library for parsing command line parameters.

%prep
%autosetup -n popt-1.19

%build
%configure --disable-static --disable-nls --enable-shared
%make_build

%install
%make_install

%files
/usr/lib/libpopt.so*
/usr/lib/libpopt.la
/usr/include/popt.h
/usr/lib/pkgconfig/popt.pc
/usr/share/man/man3
