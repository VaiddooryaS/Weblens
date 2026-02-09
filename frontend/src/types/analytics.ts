/* eslint-disable @typescript-eslint/no-explicit-any */
export interface AnalysisResponse {
  id: string;
  session_id: string;
  url: string;
  domain: string;
  analyzed_at: string;
  status: string;
  page_title: string;
  meta_description: string;
  status_code: number;
  response_time_ms: number;
  favicon_url: string;
  content_intelligence: ContentIntelligence;
  sentiment_analysis: SentimentAnalysis;
  topic_modeling: TopicModeling;
  structural_quality: StructuralQuality;
  engagement_proxies: EngagementProxies;
  backend_exposure: BackendExposure;
  domain_classification: DomainClassification;
  seo_analysis: SEOAnalysis;
  technology_stack: TechnologyStack;
  performance_metrics: PerformanceMetrics;
  security_analysis: SecurityAnalysis;
  accessibility_hints: AccessibilityHints;
  content_patterns: ContentPatterns;
  social_signals: SocialSignals;
  overall_score: number;
  grade: string;
  executive_summary: string;
}

export interface ContentIntelligence {
  word_count: number;
  sentence_count: number;
  paragraph_count: number;
  avg_sentence_length: number;
  avg_word_length: number;
  vocabulary_richness: number;
  reading_difficulty: string;
  flesch_reading_ease: number;
  flesch_kincaid_grade: number;
  gunning_fog_index: number;
  estimated_reading_time_min: number;
  seo_depth_score: number;
  content_quality_score: number;
  language_detected: string;
  top_words: { word: string; count: number }[];
  content_summary: string;
  insight: string;
}

export interface SentimentAnalysis {
  polarity: number;
  subjectivity: number;
  sentiment_label: string;
  confidence: number;
  emotional_tone: string;
  business_interpretation: string;
  trust_signal: string;
  persuasion_level: string;
  sentiment_distribution: Record<string, number>;
  key_phrases: { text: string; polarity: number; label: string }[];
  insight: string;
}

export interface TopicCluster {
  topic_id: number;
  label: string;
  keywords: string[];
  weight: number;
  coherence: number;
}

export interface TopicModeling {
  topics: TopicCluster[];
  dominant_topic: string;
  content_focus: string;
  topic_diversity: number;
  keyword_cloud: { word: string; count: number; weight: number }[];
  insight: string;
}

export interface StructuralQuality {
  heading_hierarchy: Record<string, number>;
  has_proper_h1: boolean;
  heading_count: number;
  structure_score: number;
  nav_elements: number;
  form_count: number;
  table_count: number;
  list_count: number;
  semantic_elements: Record<string, number>;
  content_sections: number;
  organization_signal: string;
  dom_depth: number;
  html_validity_hints: string[];
  insight: string;
}

export interface EngagementProxies {
  total_links: number;
  internal_links: number;
  external_links: number;
  link_density: number;
  image_count: number;
  video_count: number;
  audio_count: number;
  media_to_text_ratio: number;
  interactive_elements: number;
  cta_count: number;
  social_links: string[];
  engagement_score: number;
  media_optimization: Record<string, any>;
  insight: string;
}

export interface BackendExposure {
  embedded_json: { type: string; schema_type: string; preview: string; significance: string }[];
  api_references: { endpoint: string; type: string; method: string; significance: string }[];
  graphql_hints: string[];
  robots_txt: any;
  sitemap_info: any;
  http_headers: Record<string, string>;
  security_headers: Record<string, any>;
  server_info: string;
  cdn_detected: string;
  infrastructure_signals: string[];
  cookies_analysis: { name: string; domain: string; secure: boolean; purpose: string }[];
  exposed_endpoints: string[];
  insight: string;
}

export interface DomainClassification {
  primary_type: string;
  confidence: number;
  secondary_types: string[];
  signals: string[];
  industry_hints: string[];
  monetization_model: string;
  target_audience: string;
  insight: string;
}

export interface SEOAnalysis {
  title_tag: string;
  title_length: number;
  title_score: number;
  meta_description: string;
  meta_description_length: number;
  meta_keywords: string[];
  canonical_url: string;
  og_tags: Record<string, string>;
  twitter_cards: Record<string, string>;
  structured_data: { type: string; name: string; description: string }[];
  h1_tags: string[];
  img_alt_coverage: number;
  internal_link_score: number;
  url_structure_score: number;
  mobile_hints: Record<string, any>;
  overall_seo_score: number;
  recommendations: string[];
  insight: string;
}

export interface TechnologyStack {
  frameworks: string[];
  cms: string;
  javascript_libraries: string[];
  css_frameworks: string[];
  analytics_tools: string[];
  advertising: string[];
  hosting_hints: string[];
  cdn: string;
  server_technology: string;
  programming_language_hints: string[];
  tag_managers: string[];
  payment_processors: string[];
  detected_technologies: { name: string; category: string; confidence: number }[];
  insight: string;
}

export interface PerformanceMetrics {
  response_time_ms: number;
  page_size_bytes: number;
  page_size_human: string;
  compression_enabled: boolean;
  compression_type: string;
  resource_counts: Record<string, number>;
  estimated_load_time: string;
  optimization_score: number;
  caching_headers: Record<string, string>;
  render_blocking_resources: number;
  inline_styles: number;
  inline_scripts: number;
  recommendations: string[];
  insight: string;
}

export interface SecurityAnalysis {
  https: boolean;
  hsts: boolean;
  content_security_policy: boolean;
  x_frame_options: boolean;
  x_content_type_options: boolean;
  referrer_policy: string;
  permissions_policy: boolean;
  security_score: number;
  vulnerabilities: string[];
  recommendations: string[];
  insight: string;
}

export interface AccessibilityHints {
  has_lang_attribute: boolean;
  images_with_alt: number;
  images_without_alt: number;
  form_labels: number;
  aria_landmarks: number;
  skip_navigation: boolean;
  color_contrast_hints: string[];
  accessibility_score: number;
  recommendations: string[];
  insight: string;
}

export interface ContentPatterns {
  content_freshness: string;
  update_frequency_hints: string;
  content_categories: string[];
  popular_content_signals: { title: string; url: string; type: string }[];
  content_length_category: string;
  multimedia_strategy: string;
  content_monetization: string[];
  insight: string;
}

export interface SocialSignals {
  social_platforms: { platform: string; url: string }[];
  share_buttons: boolean;
  open_graph_complete: boolean;
  twitter_card_complete: boolean;
  social_proof_elements: string[];
  community_signals: string[];
  insight: string;
}
