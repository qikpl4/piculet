Name:           sqlite
Version:        3.50.0
Release:        1
AutoReqProv:    no
Summary:        SQLite library and command line shell
License:        Public Domain
URL:            https://www.sqlite.org/
Source0:        https://www.sqlite.org/2025/sqlite-autoconf-3500000.tar.gz
BuildRequires:  cc

%description
SQLite is an embeddable SQL database engine.

%prep
%autosetup -n sqlite-autoconf-3500000

%build
%set_build_flags
./configure --prefix=/usr --host=%{_host} --disable-readline --disable-static --enable-shared
make %{?_smp_mflags}

%install
make install DESTDIR=%{buildroot}

%files
/usr/bin/sqlite3
/usr/lib/libsqlite3.so*
/usr/lib/pkgconfig/sqlite3.pc
/usr/include/sqlite3.h
/usr/include/sqlite3ext.h
/usr/share/man
