Name:           scdoc
Version:        1.11.5
Release:        1
AutoReqProv:    no
Summary:        Tool for generating man pages from a markdown-like syntax
License:        MIT
URL:            https://git.sr.ht/~sircmpwn/scdoc
Source0:        https://git.sr.ht/~sircmpwn/scdoc/archive/1.11.5.tar.gz
BuildRequires:  cc

%description
scdoc is a tool designed to make writing man pages easier.

%prep
%autosetup -n scdoc-1.11.5

%build
make CC="%{__cc}" CFLAGS="%{optflags}" PREFIX=/usr

%install
make install DESTDIR=%{buildroot} PREFIX=/usr

%files
/usr/bin/scdoc
/usr/share/man/man1/scdoc.1
/usr/share/man/man5/scdoc.5
/usr/share/pkgconfig/scdoc.pc
