import type { Locale } from '../i18n';
import { coreTopics } from './phase1-core';
import { nearbyTopics } from './phase1-nearby';
export interface TopicCopy {
 title: string; description: string; lead: string;
 sections: { h2: string; paragraphs: string[]; bullets?: string[] }[];
 faqs: [string, string][];
}
export interface Topic {
 slug: string; category: 'heritage'|'visit'|'nearby'|'itinerary';
 map: string; sources: {url:string;label:string}[]; related: string[];
 copy: Record<Locale, TopicCopy>;
}
export const topics: Topic[] = [...coreTopics, ...nearbyTopics];
export const topicPath = (slug: string, locale: Locale) => `${locale === 'vi' ? '' : '/' + locale}/${slug}/`;
export const hubPath = (locale: Locale) => locale === 'vi' ? '/cam-nang-chua-cau/' : `/${locale}/guide/`;
export const topicAlternates = (slug: string, base: string) => [
 ...(['vi','en','zh'] as Locale[]).map(locale => ({lang: locale === 'zh' ? 'zh-Hant' : locale, href: new URL(topicPath(slug, locale), base).href})),
 {lang:'x-default',href:new URL(topicPath(slug,'vi'),base).href}
];
export const topicUi = {
 vi: {hub:'Cẩm nang Chùa Cầu',more:'Đọc tiếp',faq:'Câu hỏi thường gặp',sources:'Nguồn và kiểm chứng',date:'Đối chiếu nguồn: 27/11/2026',map:'Mở bản đồ địa điểm',contents:'Trong bài',credit:'Biên soạn: Ban biên tập Chùa Cầu',photo:'Chùa Cầu, ảnh tư liệu 01/08/2024; không phải ảnh các điểm lân cận.'},
 en: {hub:'Chùa Cầu visitor guide',more:'Continue exploring',faq:'Frequently asked questions',sources:'Sources and verification',date:'Sources checked: 27 November 2026',map:'Open location map',contents:'On this page',credit:'Edited by the Chùa Cầu editorial team',photo:'Chùa Cầu, archive photograph from 1 August 2024; this does not depict nearby venues.'},
 zh: {hub:'日本橋旅遊指南',more:'延伸閱讀',faq:'常見問題',sources:'來源與核實方式',date:'來源核對：2026年11月27日',map:'開啟地點地圖',contents:'文章導覽',credit:'編寫：Chùa Cầu 編輯團隊',photo:'日本橋資料照片，攝於2024年8月1日；並非周邊場館照片。'}
};
