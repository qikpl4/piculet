Name:           curl
Version:        8.24.0
Release:        1
AutoReqProv:    no
Summary:        Command line tool for transferring data with URLs
License:        curl
URL:            https://curl.se/
Source0:        https://curl.se/download/curl-8.24.0.tar.xz
BuildRequires:  cc pkgconf
Requires:       zlib libressl zstd

%description
curl is a command line tool and library for transferring data with URLs,
built against LibreSSL, zlib and zstd.

%prep
%autosetup -n curl-8.24.0

%build
%configure --disable-static --disable-docs --disable-manual \
  --with-openssl --with-zlib --with-zstd \
  --without-brotli --without-libpsl --without-libidn2 \
  --without-ldap --without-libssh2 --without-nghttp2 --without-ngtcp2 \
  --without-gssapi --without-librtmp --disable-ldap --disable-ldaps
%make_build

%install
%make_install

%files
/usr/bin/curl
/usr/bin/curl-config
/usr/bin/wcurl
/usr/include/curl
/usr/lib/libcurl.la
/usr/lib/libcurl.so*
/usr/lib/pkgconfig/libcurl.pc
/usr/share/aclocal/libcurl.m4
