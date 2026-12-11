function Image(image)
  if image.src:match('^https?://') then
    local fetched, mime_type, contents = pcall(pandoc.mediabag.fetch, image.src)
    if fetched then
      pandoc.mediabag.insert(image.src, mime_type, contents)
    else
      io.stderr:write('WARNING: Using image description for ' .. image.src .. '\n')
      return image.caption
    end
  end
end
