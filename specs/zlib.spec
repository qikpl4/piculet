Name:           zlib
Version:        1.3.1
Release:        1
AutoReqProv:    no
Summary:        Compression and decompression library
License:        Zlib
URL:            https://zlib.net/
Source0:        https://github.com/madler/zlib/releases/download/v1.3.1/zlib-1.3.1.tar.gz
BuildRequires:  cc

%description
zlib is a general-purpose, lossless data-compression library.

%prep
%autosetup -n zlib-1.3.1

%build
export LDSHARED="%{__cc} -shared -Wl,-soname,libz.so.1"
%set_build_flags
./configure --prefix=/usr --libdir=/usr/lib
make %{?_smp_mflags}

%install
%make_install

%files
/usr/lib/libz.so*
/usr/lib/libz.a
/usr/lib/pkgconfig/zlib.pc
/usr/include/zlib.h
/usr/include/zconf.h
/usr/share/man/man3/zlib.3
