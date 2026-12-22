Name:           strace
Version:        7.3
Release:        1
AutoReqProv:    no
Summary:        System call trace utility
License:        LGPL-2.1-or-later AND GPL-2.0-or-later
URL:            https://strace.io/
Source0:        https://github.com/strace/strace/releases/download/v7.3/strace-7.3.tar.xz
Patch0:         strace-7.3-linux-7.4.patch
BuildRequires:  cc

%description
strace is a diagnostic, debugging and instructional userspace utility for
Linux. It is used to monitor interactions between processes and the kernel,
such as system calls, signal deliveries, and changes of process state.

%prep
%setup -n strace-7.3
%{__patch} -p1 < %{PATCH0}

%build
%configure --enable-mpers=no
%make_build

%install
%make_install

%files
/usr/bin/strace
/usr/bin/strace-log-merge
/usr/share/man/man1/strace.1
/usr/share/man/man1/strace-log-merge.1
