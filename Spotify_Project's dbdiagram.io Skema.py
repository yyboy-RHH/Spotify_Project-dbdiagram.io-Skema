#Spotify_Project's dbdiagram.io Skema 

'''

Table Global_Top_Track_Daily [note:'( pk=chart_date + chartEntryData_currentRank + trackMetadata_trackUri + trackMetadata_artists_spotifyUri )']{
  missingRequiredFields  boolean 
  chart_date datetime [pk]
  chartEntryData_currentRank integer [pk]
  chartEntryData_peakRank integer
  chartEntryData_peakDate datetime
  chartEntryData_appearancesOnChart integer
  chartEntryData_consecutiveAppearancesOnChart integer
  chartEntryData_rankingMetric_value integer
  chartEntryData_entryRank integer
  chartEntryData_entryDate datetime
  labels varchar
  trackMetadata_displayImageUri varchar(80)
  trackMetadata_releaseDate datetime
  trackMetadata_trackUri varchar(80) [pk]
  trackMetadata_artists_spotifyUri varchar(80) [pk]
  } 

  Table Artists [note:'(用artistid搜尋的, pk=trackMetadata_artists_spotifyUri+genres_id)']{
    trackMetadata_artists_spotifyUri varchar(80) [pk]
    genres_id varchar(80) [pk]
    artist_name varchar(80)
    artist_followers integer 
    artist_popularity integer
  }

  Table Artist_Albums [note:'(用artistid搜尋的)']{
    album_id varchar(80) [pk]
    album_name varchar(80) [note:'(會列出很多個album)']
    album_release_date datetime
    album_category varchar(80) [note:'(專輯、單曲、合輯、客串)']
    album_total_tracks varchar(80) [note:'(有多少歌曲)']
    trackMetadata_artists_spotifyUri varchar(80)
    trackMetadata_trackUri varchar(80)
  }

  Table Tracks [note:'(用trackid搜尋']{ 
    trackMetadata_trackUri varchar(80) [pk]
    track_name varchar(80)
    track_disc_number integer [note:'(描述了專輯中的碟片數量,通常為1,除非該專輯由多個碟片組成)']
    track_duration_ms integer [note:'(以毫秒為單位的軌道長度)']
    track_explicit boolean [note:'(描述歌曲是否包含不雅歌詞(true表示有,false表示沒有或未知))']
    track_popularity integer
    trackMetadata_artists_spotifyUri varchar(80) [note:'(ex.3Me35AWHCGqW4sZ7bWWJt1)']
    album_id varchar(80)
  }

  Table Tracks_Audio_Features [note:'(用trackid搜尋)']{ 
    trackMetadata_trackUri varchar(80) [pk]
    acousticness decimal(14,6) [note:'(聲學性 ex.0.255)']
    danceability decimal(14,6) [note:'(可舞性 ex.0.751)']
    energy decimal(14,6) [note:'(能量 ex 0.819)']
    instrumentalness decimal(14,6) [note:'(原聲度 ex 0 是否為純音樂:接近1可能是純音樂, 接近0含較多的人聲)']
    liveness decimal(14,6) [note:'(活力度 ex 0.236 )']
    valence decimal(14,6) [note:'(正向性 ex 0.697)']
  } 

  Table Tracks_Audio_analyses [note:'(用trackid搜尋)']{ 
    trackMetadata_trackUri varchar(80) [pk]
    track_end_of_fade_in float
    track_start_of_fade_out float
    track_loudness float [note:'(響度 ex 0.236 )']
    track_tempo float [note:'(曲目節奏 ex 131.842)']
    track_tempo_confidence float
  } 

 Table Genres { 
   genres_id varchar(80) [pk]
   genres_name varchar(80) [note:'資料會從Artists_Related_Artist的genres來的'] 
  }


  ref: Artists.trackMetadata_artists_spotifyUri < Global_Top_Track_Daily.trackMetadata_artists_spotifyUri
  ref: Tracks.trackMetadata_trackUri < Global_Top_Track_Daily.trackMetadata_trackUri
  ref: Artists.trackMetadata_artists_spotifyUri < Tracks.trackMetadata_artists_spotifyUri
  ref: Artists.trackMetadata_artists_spotifyUri < Artist_Albums.trackMetadata_artists_spotifyUri 
  ref: Tracks.trackMetadata_trackUri - Tracks_Audio_Features.trackMetadata_trackUri
  ref: Tracks.album_id > Artist_Albums.album_id
  ref: Tracks.trackMetadata_trackUri - Tracks_Audio_analyses.trackMetadata_trackUri
  ref: Artists.genres_id <> Genres.genres_id

'''