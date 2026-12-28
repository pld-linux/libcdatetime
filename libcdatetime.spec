# m4/libcerror.m4
%define		libcerror_ver	20120425
Summary:	Library to support cross-platform C date and time functions
Summary(pl.UTF-8):	Biblioteka wspierająca wieloplatformowe funkcje obsługi daty i czasu w C
Name:		libcdatetime
Version:	20260703
Release:	1
License:	LGPL v3+
Group:		Libraries
#Source0Download: https://github.com/libyal/libcdatetime/releases
Source0:	https://github.com/libyal/libcdatetime/releases/download/%{version}/%{name}-alpha-%{version}.tar.gz
# Source0-md5:	0d710feac199ab08c7cd59432444fb7f
URL:		https://github.com/libyal/libcdatetime/
BuildRequires:	autoconf >= 2.71
BuildRequires:	automake >= 1.6
BuildRequires:	gettext-tools >= 0.21
BuildRequires:	libcerror-devel >= %{libcerror_ver}
BuildRequires:	libtool >= 2:2
BuildRequires:	pkgconfig
Requires:	libcerror%{?_isa} >= %{libcerror_ver}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
libcdatetime is a library to support cross-platform C date and time
functions.

%description -l pl.UTF-8
libcdatetime to biblioteka wspierająca wieloplatformowe funkcje
obsługi daty i czasu w C.

%package devel
Summary:	Header files for libcdatetime library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libcdatetime
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	libcerror-devel%{?_isa} >= %{libcerror_ver}

%description devel
Header files for libcdatetime library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libcdatetime.

%package static
Summary:	Static libcdatetime library
Summary(pl.UTF-8):	Statyczna biblioteka libcdatetime
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static libcdatetime library.

%description static -l pl.UTF-8
Statyczna biblioteka libcdatetime.

%prep
%setup -q

%build
%{__gettextize}
%{__libtoolize}
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
%configure
%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# obsoleted by pkg-config
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libcdatetime.la

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog README
%{_libdir}/libcdatetime.so.*.*.*
%ghost %{_libdir}/libcdatetime.so.1

%files devel
%defattr(644,root,root,755)
%{_libdir}/libcdatetime.so
%{_includedir}/libcdatetime
%{_includedir}/libcdatetime.h
%{_pkgconfigdir}/libcdatetime.pc
%{_mandir}/man3/libcdatetime.3*

%files static
%defattr(644,root,root,755)
%{_libdir}/libcdatetime.a
