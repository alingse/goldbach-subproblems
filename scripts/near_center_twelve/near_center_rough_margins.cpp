// Three counts on the same interval give a lower bound for two deep hits.
// The exact joint table and the right semiprime count are independent audits.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint32_t;
using Wide = std::uint64_t;
using Big = unsigned __int128;
constexpr Word wheel = 210;
constexpr Wide family_step = 14841476269620ULL;
struct Prime { Word p, inverse; };
struct Hit { Word p, left, right; };
using Table = std::array<Wide,25>;

Big power(Wide u, unsigned k) {
    Big r=1;
    for (unsigned i=0;i<k;++i) r*=u;
    return r;
}

Word root_ceil(Wide t, unsigned k) {
    Word z=static_cast<Word>(std::pow(static_cast<long double>(t),1.0L/k));
    while (power(z,k)<t) ++z;
    while (z>0 && power(z-1,k)>=t) --z;
    return z;
}

std::vector<Prime> primes_to(Word limit) {
    std::vector<bool> composite(limit+1);
    std::vector<Prime> ps;
    std::array<Word,wheel> neg{};
    for (Word r=1;r<wheel;++r) {
        if (std::gcd(r,wheel)!=1) continue;
        Word j=1;
        while ((1+r*j)%wheel) ++j;
        neg[r]=j;
    }
    for (Word p=2;p<=limit;++p) {
        if (composite[p]) continue;
        for (Wide u=Wide(p)*p;u<=limit;u+=p) composite[u]=true;
        if (wheel%p==0) continue;
        Word inv=(1+Wide(neg[p%wheel])*p)/wheel;
        ps.push_back({p,inv});
    }
    return ps;
}

void strike(std::vector<Hit>& hits, unsigned char label, Word n,
            std::vector<unsigned char>& left, std::vector<unsigned char>& right) {
    for (auto& h:hits) {
        Word j=h.left;
        for (;j<n;j+=h.p) left[j]=label;
        h.left=j-n;
        j=h.right;
        for (;j<n;j+=h.p) right[j]=label;
        h.right=j-n;
    }
}

Table paired_columns(Wide t, Wide lo, Wide hi, const std::vector<Prime>& ps,
                     Word shallow4, Word shallow3, Word deep, Word chunk) {
    Table table{};
    std::vector<unsigned char> left(chunk),right(chunk);
    for (Word r=0;r<wheel;++r) {
        if (std::gcd(r,wheel)!=1 || std::gcd(t-r,Wide(wheel))!=1) continue;
        const Wide first=lo+(r+wheel-lo%wheel)%wheel;
        const Wide length=(hi-1-first)/wheel+1;
        std::array<std::vector<Hit>,4> layers;
        for (const auto [p,inv]:ps) {
            if (Wide(p)*p>t-lo) break;
            const Word a=((p-first%p)%p)*inv%p, b=((t-first)%p)*inv%p;
            const unsigned label=(p>=shallow4)+(p>=shallow3)+(p>=deep);
            layers[label].push_back({p,a,b});
        }
        for (Wide offset=0;offset<length;offset+=chunk) {
            const Word n=std::min<Wide>(chunk,length-offset);
            std::fill_n(left.begin(),n,4);
            std::fill_n(right.begin(),n,4);
            // The smallest prime factor, if present, makes the last mark.
            for (int level=3;level>=0;--level)
                strike(layers[level],level,n,left,right);
            for (Word j=0;j<n;++j) ++table[5*left[j]+right[j]];
        }
    }
    return table;
}

Wide intersection(const Table& table, unsigned l, unsigned r) {
    Wide sum=0;
    for (unsigned i=l;i<=4;++i)
        for (unsigned j=r;j<=4;++j) sum+=table[5*i+j];
    return sum;
}

struct SingleHit { Word p, next; };

// In each pass at most one coordinate is tested to the deep cutoff. Enumerate
// the RIGHT coordinates upwards, in the opposite direction to paired_columns.
std::array<Wide,2> mixed_only(Wide t, Wide lo, Wide hi, const std::vector<Prime>& ps,
                              Word w4, Word w3, Word deep, unsigned mode, Word chunk) {
    std::array<Wide,2> out{};
    std::vector<unsigned char> alive(chunk);
    const Wide low_y=t-hi+1, high_y=t-lo;
    const Word left0=mode==1?deep:w4, right0=mode==2?deep:w4;
    const Word left1=mode==1?deep:w3, right1=mode==2?deep:w3;
    for (Word r=0;r<wheel;++r) {
        if (std::gcd(r,wheel)!=1 || std::gcd(t-r,Wide(wheel))!=1) continue;
        const Wide first=low_y+(r+wheel-low_y%wheel)%wheel;
        const Wide length=(high_y-first)/wheel+1;
        std::vector<SingleHit> base,more;
        for (const auto [p,inv]:ps) {
            if (p>=std::max(left1,right1)) break;
            if (p<left1) (p<left0?base:more).push_back({p,Word(((t-first)%p)*inv%p)});
            if (p<right1) (p<right0?base:more).push_back({p,Word(((p-first%p)%p)*inv%p)});
        }
        auto cross=[&](std::vector<SingleHit>& factors, Word n) {
            for (auto& f:factors) {
                Word i=f.next;
                for (;i<n;i+=f.p) alive[i]=0;
                f.next=i-n;
            }
        };
        for (Wide offset=0;offset<length;offset+=chunk) {
            const Word n=std::min<Wide>(chunk,length-offset);
            std::fill_n(alive.begin(),n,1);
            cross(base,n);
            out[0]+=std::count(alive.begin(),alive.begin()+n,1);
            if (!more.empty()) {
                cross(more,n);
                out[1]+=std::count(alive.begin(),alive.begin()+n,1);
            }
        }
    }
    return out;
}

Wide possible_composites(Wide low, Wide high, Word deep, const std::vector<Prime>& ps) {
    Wide count=0;
    const auto by_p=[](const Prime& p,Wide v) { return p.p<v; };
    for (auto a=std::lower_bound(ps.begin(),ps.end(),deep,by_p);
         a!=ps.end() && Wide(a->p)*a->p<=high; ++a) {
        Wide min_b=std::max<Wide>(a->p,(low+a->p-1)/a->p), stop=high/a->p+1;
        count+=std::lower_bound(a,ps.end(),stop,by_p)-std::lower_bound(a,ps.end(),min_b,by_p);
    }
    return count;
}

int main(int argc,char** argv) {
    const unsigned first=argc>1?std::stoul(argv[1]):1, last=argc>2?std::stoul(argv[2]):12;
    const Word chunk=argc>3?std::stoul(argv[3]):1u<<21;
    const bool margins=argc==5 && std::string(argv[4])=="--margins";
    const bool qualify=argc==5 && std::string(argv[4])=="--qualify";
    if (first<1 || first>last || last>12 || !chunk || chunk>(1u<<24) ||
        (argc>4 && !margins && !qualify))
        throw std::invalid_argument("expected 1 <= first <= last <= 12, positive chunk <= 2^24");
    const Wide tmax=family_step*last;
    const auto ps=primes_to(2*root_ceil(tmax/2,2));
    for (unsigned member=first;member<=last;++member) for (unsigned end=0;end<2;++end) {
        const Wide t=family_step*member-262+2*end;
        if (qualify) {
            if (end==1) continue;
            const Wide lo=(t+2)/3, hi=(403*t+1199)/1200;
            const Word full=root_ceil(t-lo,2)+1;
            if (ps.back().p<full) throw std::logic_error("qualification prime range");
            auto count=mixed_only(t,lo,hi,ps,full,full,full,0,chunk);
            std::cout<<member<<' '<<t<<' '<<lo<<' '<<hi<<' '<<count[0]<<std::endl;
            continue;
        }
        const Wide lo=(2045*t+4095)/4096, hi=(16361*t+32767)/32768;
        const Word deep=root_ceil(t/2,2), shallow4=root_ceil(t,4), shallow3=root_ceil(t,3);
        if (!(lo<hi && hi<=t/2 && (t-lo)/deep<ps.back().p))
            throw std::logic_error("interval or factor range");
        if (margins) {
            std::cout<<member<<' '<<end;
            for (unsigned pass=0;pass<3;++pass) {
                const auto count=mixed_only(t,lo,hi,ps,shallow4,shallow3,deep,pass,chunk);
                std::cout<<' '<<count[0]<<' '<<count[1];
            }
            std::cout<<std::endl;
            continue;
        }
        const auto table=paired_columns(t,lo,hi,ps,shallow4,shallow3,deep,chunk);
        const Wide q=intersection(table,3,3), truth=intersection(table,4,4);
        const Wide cost=possible_composites(t-hi+1,t-lo,deep,ps);
        if (intersection(table,3,1)!=intersection(table,4,1) || q-truth>cost)
            throw std::logic_error("left exactness or factor charge");
        std::cout<<member<<' '<<end<<' '<<t<<' '<<lo<<' '<<hi<<' '<<deep<<' '<<shallow4
                 <<' '<<shallow3<<' '<<q<<' '<<truth<<' '<<cost;
        for (unsigned level:{1u,2u}) {
            const Wide both=intersection(table,level,level);
            const Wide l=intersection(table,3,level), r=intersection(table,level,3);
            Wide middle=0;
            for (unsigned i=level;i<3;++i)
                for (unsigned j=level;j<3;++j) middle+=table[5*i+j];
            if (both+q!=l+r+middle) throw std::logic_error("mixed marginal identity");
            std::cout<<' '<<both<<' '<<l<<' '<<r<<' '<<middle;
        }
        std::cout<<std::endl;
    }
}
