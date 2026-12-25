/**
 * What is this page's own in its districts and subdistricts (js/area-level.js, js/area-panel.js): the scale, the brands and
 * the kinds of a row, what its line in a list says, and whether the districts of a chosen province carry its map. Pure.
 */
import {SEGMENTS, bannersOf, bannerSegmentsOf} from './model.js?v=20261225-r2';
import {buildCountScale, classify} from './scales.js?v=20261225-r2';

/** The page's own scale over the areas of a level, and the colour of one of them. */
export const scaleOf = values => buildCountScale(values);
export const fillOf = (n, scale) => classify(n, scale).fill;
/** Does the point of a row place it in an area? Every point of this register does. */
export const isPlaced = () => true;
export const brandsOf = r => bannersOf(r);
export const segmentsOf = r => bannerSegmentsOf(r);
export const SEGMENT_NAMES = SEGMENTS;
export const SEGMENT_TITLE = Object.freeze({th: 'ประเภทแบรนด์', en: 'Kinds of shop brand'});
/** The line of an outlet in a list: the brand, then the branch. */
export const labelOf = r => bannersOf(r).join(' · ');
export const nameOf = r => r.name || r.venue || '';
/** A chosen province is read by its districts, as in the newer shop demos; the whole country stays with the neighbourhoods. */
export const PROVINCE_BY_DISTRICT = true;
