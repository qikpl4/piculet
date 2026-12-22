Name:           lua
Version:        5.4.7
Release:        1
AutoReqProv:    no
Summary:        Embeddable lightweight scripting language
License:        MIT
URL:            https://www.lua.org/
Source0:        https://www.lua.org/ftp/lua-5.4.7.tar.gz
BuildRequires:  cc

%description
Lua is a powerful, efficient, lightweight, embeddable scripting language.

%prep
%autosetup -n lua-5.4.7

%build
make linux CC="%{__cc}" CFLAGS="%{optflags} -fPIC" MYCFLAGS="-fPIC"

%install
make install INSTALL_TOP=%{buildroot}/usr INSTALL_BIN=%{buildroot}%{_bindir} \
  INSTALL_INC=%{buildroot}%{_includedir} INSTALL_LIB=%{buildroot}%{_libdir} \
  INSTALL_MAN=%{buildroot}%{_mandir}/man1 \
  INSTALL_LMOD=%{buildroot}%{_datadir}/lua/5.4 \
  INSTALL_CMOD=%{buildroot}%{_libdir}/lua/5.4

%files
/usr/bin/lua
/usr/bin/luac
/usr/lib/liblua.a
/usr/include/lua.h
/usr/include/luaconf.h
/usr/include/lualib.h
/usr/include/lauxlib.h
/usr/include/lua.hpp
/usr/share/man/man1/lua.1
/usr/share/man/man1/luac.1
