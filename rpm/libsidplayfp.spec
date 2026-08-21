Name:       libsidplayfp
Summary:    SID playback library
Version:    3.1.0
Release:    1
Group:      System/Libraries
License:    GPL 2.0
URL:        https://github.com/libsidplayfp/libsidplayfp
Source:     %{name}-%{version}.tar.gz
BuildRequires: pkgconfig(libresidfp)

%description
Libsidplayfp is a fork of sidplay2 born with the aim to improve the quality of emulating the 6581, 8580 chips and the surrounding C64 system in order to play SID music better.

%package devel
Summary:    Libsidplayfp development headers and libraries
Group:      Development/Libraries
Requires:   %{name} = %{version}-%{release}

%description devel
Files required for using libsidplayfp library.

%prep
%autosetup -p1 -n %{name}-%{version}/%{name}

%build
#autoreconf -vfi
%configure
make %{?jobs:-j%jobs}

%install
rm -rf %{buildroot}
%make_install

%post -p /sbin/ldconfig

%postun -p /sbin/ldconfig

%files
%defattr(-,root,root,-)
#doc COPYING
%{_libdir}/libsidplayfp.so.7
%{_libdir}/libsidplayfp.so.7.8.0
%{_libdir}/libstilview.so.0
%{_libdir}/libstilview.so.0.0.8

%files devel
%defattr(-,root,root,-)
%{_libdir}/libsidplayfp.a
%{_libdir}/libsidplayfp.so
%{_libdir}/libstilview.a
%{_libdir}/libstilview.so
%{_libdir}/pkgconfig/libsidplayfp.pc
%{_libdir}/pkgconfig/libstilview.pc
%dir %{_includedir}/stilview
%{_includedir}/stilview/stildefs.h
%{_includedir}/stilview/stil.h
%dir %{_includedir}/sidplayfp
%{_includedir}/sidplayfp/sidbuilder.h
%{_includedir}/sidplayfp/SidConfig.h
%{_includedir}/sidplayfp/SidDatabase.h
%{_includedir}/sidplayfp/siddefs.h
%{_includedir}/sidplayfp/SidInfo.h
%{_includedir}/sidplayfp/sidplayfp.h
%{_includedir}/sidplayfp/SidTune.h
%{_includedir}/sidplayfp/SidTuneInfo.h
%{_includedir}/sidplayfp/sidversion.h
%dir %{_includedir}/sidplayfp/builders
%{_includedir}/sidplayfp/builders/sidlite.h
%{_includedir}/sidplayfp/builders/residfp.h
