Name:           make
Version:        4.4.1
Release:        1
AutoReqProv:    no
Summary:        GNU Make build automation tool
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/make/
Source0:        https://ftp.gnu.org/gnu/make/make-4.4.1.tar.gz
BuildRequires:  cc

%description
GNU Make is a tool which controls the generation of executables and other
non-source files of a program from the program's source files.

%prep
%setup -n make-4.4.1

%build
./configure \
  --prefix=/usr \
  --host=x86_64-linux-musl \
  CC="%{__cc}" \
  CFLAGS="-O2 -g0"
make -j%{?jobs:-2}

%install
make install DESTDIR=%{buildroot}

%files
/usr/bin/make
/usr/include/gnumake.h
/usr/share/info/make.info
/usr/share/info/make.info-1
/usr/share/info/make.info-2
/usr/share/info/make.info-3
/usr/share/man/man1/make.1
