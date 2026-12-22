Name:           file
Version:        5.46
Release:        1
AutoReqProv:    no
Summary:        The file utility determines the file type
License:        BSD-2-Clause
URL:            https://www.darwinsys.com/file/
Source0:        https://astron.com/pub/file/file-5.46.tar.gz
BuildRequires:  cc

%description
The file utility determines the file type of a file.

%prep
%autosetup -n file-5.46

%build
%configure --disable-static --disable-libseccomp --disable-zstdlib
%make_build

%install
%make_install

%files
/usr/bin/file
/usr/lib/libmagic.so*
/usr/lib/libmagic.la
/usr/include/magic.h
/usr/lib/pkgconfig/libmagic.pc
/usr/share/misc/magic.mgc
/usr/share/man
