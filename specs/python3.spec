Name:           python3
Version:        3.14.11
Release:        1
AutoReqProv:    no
Summary:        Python 3 interpreter and standard library
License:        PSF-2.0
URL:            https://www.python.org/
Source0:        https://www.python.org/ftp/python/3.14.11/Python-3.14.11.tar.xz
BuildRequires:  cc

%description
Python is an interpreted, interactive, object-oriented programming language.
This package provides the Python 3.14 interpreter, standard library and
development headers used by the build system.

%prep
%setup -n Python-3.14.11

%build
PKG_CONFIG=/bin/false ./configure \
  --prefix=/usr \
  --without-ensurepip \
  --disable-test-modules \
  --disable-shared \
  CC="%{__cc}" \
  CFLAGS="-O2 -g0"
make -j%{?jobs:-2}

%install
make install DESTDIR=%{buildroot}

%files
/usr/bin/idle3
/usr/bin/idle3.14
/usr/bin/pydoc3
/usr/bin/pydoc3.14
/usr/bin/python3
/usr/bin/python3.14
/usr/bin/python3-config
/usr/bin/python3.14-config
/usr/include/python3.14
/usr/lib/libpython3.14.a
/usr/lib/pkgconfig/python-3.14-embed.pc
/usr/lib/pkgconfig/python-3.14.pc
/usr/lib/pkgconfig/python3-embed.pc
/usr/lib/pkgconfig/python3.pc
/usr/lib/python3.14
/usr/share/man/man1/python3.1
/usr/share/man/man1/python3.14.1
