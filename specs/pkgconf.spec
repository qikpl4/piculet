Name:           pkgconf
Version:        3.0.11
Release:        1
AutoReqProv:    no
Summary:        Package compiler and linker metadata toolkit
License:        ISC
URL:            https://distfiles.ariadne.space/pkgconf/
Source0:        https://distfiles.ariadne.space/pkgconf/pkgconf-3.0.11.tar.xz
BuildRequires:  cc

%description
pkgconf is a program which helps to configure compiler and linker flags for
development libraries.

%prep
%autosetup -n pkgconf-3.0.11

%build
%configure --disable-shared --enable-static
%make_build

%install
%make_install
ln -sf pkgconf %{buildroot}%{_bindir}/pkg-config

%files
/usr/bin/pkgconf
/usr/bin/pkg-config
/usr/bin/bomtool
/usr/bin/spdxtool
/usr/bin/pccritic
/usr/lib/libpkgconf.a
/usr/lib/libpkgconf.la
/usr/lib/pkgconfig/libpkgconf.pc
/usr/include/pkgconf
/usr/share/man
/usr/share/aclocal
/usr/share/doc/pkgconf
